from __future__ import annotations

import io
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from krishi_rakshak import create_app
from krishi_rakshak.model import CropClassifier
from krishi_rakshak.service import AnalysisService


class StubWeatherClient:
    def lookup(self, location, latitude=None, longitude=None, enabled=True):
        if not enabled:
            return {"status": "skipped", "source": None, "message": "Disabled in test."}
        return {
            "status": "live",
            "source": "Test weather",
            "location": {
                "label": location or "Test field",
                "latitude": 13.0,
                "longitude": 74.8,
                "timezone": "Asia/Kolkata",
            },
            "current": {
                "observed_at": "2026-08-30T12:00",
                "temperature_c": 29.0,
                "relative_humidity_pct": 82,
                "precipitation_mm": 1.2,
                "wind_speed_kmh": 8.0,
                "weather_code": 61,
            },
            "forecast": {
                "dates": ["2026-08-30", "2026-08-31", "2026-09-01"],
                "precipitation_probability_max_pct": [70, 60, 45],
                "precipitation_sum_mm": [8.0, 4.0, 1.0],
                "temperature_max_c": [31.0, 30.0, 30.0],
                "temperature_min_c": [24.0, 24.0, 23.0],
            },
        }


def image_bytes(color=(50, 150, 70), size=(320, 320)) -> io.BytesIO:
    output = io.BytesIO()
    Image.new("RGB", size, color).save(output, format="PNG")
    output.seek(0)
    return output


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.database = str(Path(self.temporary_directory.name) / "test.db")
        classifier = CropClassifier("demo", "test/model")
        service = AnalysisService(
            model_mode="demo",
            model_name="test/model",
            weather_timeout_seconds=0.1,
            max_image_bytes=2 * 1024 * 1024,
            classifier=classifier,
            weather_client=StubWeatherClient(),
        )
        self.app = create_app(
            {
                "TESTING": True,
                "DATABASE": self.database,
                "MODEL_MODE": "demo",
                "MODEL_NAME": "test/model",
                "MAX_CONTENT_LENGTH": 2 * 1024 * 1024,
                "MAX_IMAGE_BYTES": 2 * 1024 * 1024,
                "MAX_IMAGE_MB": 2,
                "HISTORY_LIMIT": 20,
            },
            analysis_service=service,
        )
        self.client = self.app.test_client()
        self.client_id = "test-client-12345678"

    def tearDown(self):
        self.temporary_directory.cleanup()

    def test_health_reports_demo_mode(self):
        response = self.client.get("/api/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["model"]["active_mode"], "demo")

    def test_analysis_combines_image_weather_soil_and_history(self):
        response = self.client.post(
            "/api/analyse",
            data={
                "image": (image_bytes(), "tomato-leaf.png"),
                "crop": "Tomato",
                "demo_scenario": "early_blight",
                "location": "Surathkal, Karnataka",
                "weather_enabled": "true",
                "soil_ph": "6.5",
                "soil_moisture": "58",
            },
            headers={"X-Client-ID": self.client_id},
            content_type="multipart/form-data",
        )
        self.assertEqual(response.status_code, 200, response.get_data(as_text=True))
        result = response.get_json()
        self.assertEqual(result["diagnosis"]["disease"], "Early blight")
        self.assertTrue(result["diagnosis"]["confidence_is_simulated"])
        self.assertEqual(result["weather"]["status"], "live")
        self.assertEqual(result["soil"]["ph"], 6.5)
        self.assertIn(
            result["early_warning"]["level"], {"moderate", "high", "critical"}
        )

        history = self.client.get(
            "/api/history", headers={"X-Client-ID": self.client_id}
        ).get_json()["history"]
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["filename"], "tomato-leaf.png")

        with sqlite3.connect(self.database) as connection:
            stored = json.loads(
                connection.execute("SELECT result_json FROM analyses").fetchone()[0]
            )
        self.assertNotIn("weather", stored)
        self.assertNotIn("soil", stored)
        self.assertNotIn("latitude", json.dumps(stored))

    def test_history_is_scoped_to_client_identifier(self):
        self.client.post(
            "/api/analyse",
            data={
                "image": (image_bytes(), "leaf.png"),
                "demo_scenario": "healthy",
                "weather_enabled": "false",
            },
            headers={"X-Client-ID": self.client_id},
            content_type="multipart/form-data",
        )
        response = self.client.get(
            "/api/history", headers={"X-Client-ID": "another-client-87654321"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["history"], [])

    def test_missing_client_identifier_is_rejected(self):
        response = self.client.get("/api/history")
        self.assertEqual(response.status_code, 400)

    def test_missing_image_is_rejected(self):
        response = self.client.post(
            "/api/analyse",
            data={"demo_scenario": "healthy"},
            headers={"X-Client-ID": self.client_id},
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("Upload", response.get_json()["error"])

    def test_non_image_upload_is_rejected(self):
        response = self.client.post(
            "/api/analyse",
            data={
                "image": (io.BytesIO(b"not an image"), "leaf.png"),
                "demo_scenario": "healthy",
            },
            headers={"X-Client-ID": self.client_id},
            content_type="multipart/form-data",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("readable", response.get_json()["error"])

    def test_invalid_demo_scenario_is_rejected(self):
        response = self.client.post(
            "/api/analyse",
            data={
                "image": (image_bytes(), "leaf.png"),
                "demo_scenario": "invented-disease",
            },
            headers={"X-Client-ID": self.client_id},
            content_type="multipart/form-data",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("Unknown demo scenario", response.get_json()["error"])

    def test_out_of_range_soil_value_is_rejected(self):
        response = self.client.post(
            "/api/analyse",
            data={
                "image": (image_bytes(), "leaf.png"),
                "demo_scenario": "healthy",
                "soil_ph": "15",
            },
            headers={"X-Client-ID": self.client_id},
            content_type="multipart/form-data",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("between 0 and 14", response.get_json()["error"])

    def test_unsupported_crop_is_rejected(self):
        response = self.client.post(
            "/api/analyse",
            data={
                "image": (image_bytes(), "leaf.png"),
                "demo_scenario": "healthy",
                "crop": "Rice",
            },
            headers={"X-Client-ID": self.client_id},
            content_type="multipart/form-data",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("supported crop list", response.get_json()["error"])


if __name__ == "__main__":
    unittest.main()
