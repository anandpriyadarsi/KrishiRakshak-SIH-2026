from __future__ import annotations

import unittest

from krishi_rakshak.advisories import advisory_for
from krishi_rakshak.model import humanise_label
from krishi_rakshak.risk import assess_early_warning


class ModelLabelTests(unittest.TestCase):
    def test_plant_village_label_is_humanised(self):
        crop, disease, healthy = humanise_label("Tomato___Late_blight")
        self.assertEqual(crop, "Tomato")
        self.assertEqual(disease, "Late blight")
        self.assertFalse(healthy)

    def test_crop_alias_is_normalised(self):
        crop, disease, healthy = humanise_label("Pepper,_bell___healthy")
        self.assertEqual(crop, "Pepper (Bell)")
        self.assertEqual(disease, "Healthy")
        self.assertTrue(healthy)


class RiskFusionTests(unittest.TestCase):
    def _classification(self):
        return {
            "healthy": False,
            "source": "real_model",
            "disease": "Late blight",
        }

    def test_wet_weather_increases_blight_priority(self):
        advisory = advisory_for("Late blight", healthy=False)
        dry = {
            "status": "live",
            "current": {
                "relative_humidity_pct": 45,
                "precipitation_mm": 0,
                "temperature_c": 26,
            },
            "forecast": {
                "precipitation_probability_max_pct": [10, 15, 20],
                "precipitation_sum_mm": [0, 0, 0],
            },
        }
        wet = {
            "status": "live",
            "current": {
                "relative_humidity_pct": 88,
                "precipitation_mm": 2,
                "temperature_c": 24,
            },
            "forecast": {
                "precipitation_probability_max_pct": [80, 70, 50],
                "precipitation_sum_mm": [12, 6, 3],
            },
        }
        dry_score = assess_early_warning(
            self._classification(), advisory, dry, {"ph": None, "moisture_pct": None}
        )["score"]
        wet_score = assess_early_warning(
            self._classification(), advisory, wet, {"ph": None, "moisture_pct": None}
        )["score"]
        self.assertGreater(wet_score, dry_score)

    def test_yield_output_is_labelled_as_indicator(self):
        result = assess_early_warning(
            self._classification(),
            advisory_for("Late blight", healthy=False),
            {"status": "skipped"},
            {"ph": None, "moisture_pct": None},
        )
        self.assertIn("not a crop-yield prediction", result["yield_risk"]["message"])


if __name__ == "__main__":
    unittest.main()
