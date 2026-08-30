"""Flask application factory for KrishiRakshak."""

from __future__ import annotations

from typing import Any

from flask import Flask, jsonify, render_template, request
from werkzeug.exceptions import RequestEntityTooLarge

from .advisories import SUPPORTED_CROPS
from .config import Config
from .database import (
    InvalidClientId,
    initialise_database,
    list_history,
    save_analysis,
    validate_client_id,
)
from .model import DEMO_SCENARIOS, ModelUnavailableError
from .service import AnalysisService, RequestValidationError


def _form_fields() -> dict[str, Any]:
    return {
        "crop": request.form.get("crop", ""),
        "demo_scenario": request.form.get("demo_scenario", ""),
        "location": request.form.get("location", ""),
        "latitude": request.form.get("latitude"),
        "longitude": request.form.get("longitude"),
        "weather_enabled": request.form.get("weather_enabled", "true"),
        "soil_ph": request.form.get("soil_ph"),
        "soil_moisture": request.form.get("soil_moisture"),
    }


def create_app(
    test_config: dict[str, Any] | None = None,
    analysis_service: AnalysisService | None = None,
) -> Flask:
    app = Flask(
        __name__,
        instance_relative_config=True,
        template_folder="../templates",
        static_folder="../static",
    )
    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)

    initialise_database(app.config["DATABASE"])
    service = analysis_service or AnalysisService(
        model_mode=app.config["MODEL_MODE"],
        model_name=app.config["MODEL_NAME"],
        weather_timeout_seconds=app.config["WEATHER_TIMEOUT_SECONDS"],
        max_image_bytes=app.config["MAX_IMAGE_BYTES"],
    )
    app.extensions["krishi_analysis_service"] = service

    @app.after_request
    def security_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault(
            "Referrer-Policy", "strict-origin-when-cross-origin"
        )
        response.headers.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; img-src 'self' blob: data:; style-src 'self'; "
            "script-src 'self'; connect-src 'self'; base-uri 'self'; form-action 'self'",
        )
        return response

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/api/health")
    def health():
        return jsonify(
            {
                "status": "ok",
                "service": "KrishiRakshak",
                "model": service.status(),
                "weather_provider": "Open-Meteo (used only when requested)",
            }
        )

    @app.get("/api/crops")
    def crops():
        scenarios = [
            {"value": key, "label": value.disease}
            for key, value in DEMO_SCENARIOS.items()
        ]
        return jsonify({"crops": list(SUPPORTED_CROPS), "demo_scenarios": scenarios})

    @app.get("/api/history")
    def history():
        try:
            client_id = validate_client_id(request.headers.get("X-Client-ID"))
        except InvalidClientId as exc:
            return jsonify({"error": str(exc)}), 400
        entries = list_history(
            app.config["DATABASE"],
            client_id,
            limit=app.config["HISTORY_LIMIT"],
        )
        return jsonify(
            {
                "history": entries,
                "privacy": "History is scoped to a hashed identifier stored in this browser; images are not stored.",
            }
        )

    @app.post("/api/analyse")
    def analyse():
        try:
            client_id = validate_client_id(request.headers.get("X-Client-ID"))
            image = request.files.get("image")
            if image is None or not image.filename:
                raise RequestValidationError("Upload a crop image before analysing.")
            result, filename = service.analyse(image, _form_fields())
            capture = result["capture"]
            save_analysis(
                app.config["DATABASE"],
                client_id,
                filename,
                result["diagnosis"]["crop"],
                capture["location_label"],
                result,
            )
            return jsonify(result)
        except (RequestValidationError, InvalidClientId, ValueError) as exc:
            return jsonify({"error": str(exc)}), 400
        except ModelUnavailableError as exc:
            return (
                jsonify(
                    {
                        "error": str(exc),
                        "hint": "Install requirements-ml.txt or set KRISHI_MODEL_MODE=demo for a labelled UI simulation.",
                    }
                ),
                503,
            )

    @app.errorhandler(RequestEntityTooLarge)
    def image_too_large(_error):
        return (
            jsonify(
                {
                    "error": f"The upload is too large. Maximum request size is {app.config['MAX_IMAGE_MB']} MB."
                }
            ),
            413,
        )

    @app.errorhandler(404)
    def not_found(_error):
        if request.path.startswith("/api/"):
            return jsonify({"error": "API endpoint not found."}), 404
        return render_template("index.html"), 404

    return app
