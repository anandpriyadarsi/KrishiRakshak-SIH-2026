"""Application service that validates and combines all prototype signals."""

from __future__ import annotations

import io
import uuid
from datetime import datetime, timezone
from typing import Any

from PIL import Image, UnidentifiedImageError
from werkzeug.datastructures import FileStorage
from werkzeug.utils import secure_filename

from .advisories import SUPPORTED_CROPS, advisory_for
from .image_quality import assess_image_quality
from .model import CropClassifier
from .risk import assess_early_warning
from .weather import WeatherClient

ALLOWED_IMAGE_FORMATS = {"JPEG", "PNG", "WEBP"}
Image.MAX_IMAGE_PIXELS = 25_000_000


class RequestValidationError(ValueError):
    """Raised for a safe, user-correctable request error."""


def _optional_number(
    value: Any,
    name: str,
    minimum: float,
    maximum: float,
) -> float | None:
    if value in (None, ""):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise RequestValidationError(f"{name} must be a number.") from exc
    if not minimum <= number <= maximum:
        raise RequestValidationError(
            f"{name} must be between {minimum:g} and {maximum:g}."
        )
    return number


def _truthy(value: Any, default: bool = True) -> bool:
    if value in (None, ""):
        return default
    return str(value).strip().lower() in {"1", "true", "yes", "on"}


def _read_image(
    upload: FileStorage, max_image_bytes: int
) -> tuple[Image.Image, str, str]:
    filename = secure_filename(upload.filename or "crop-photo") or "crop-photo"
    payload = upload.read()
    if not payload:
        raise RequestValidationError("The uploaded image is empty.")
    if len(payload) > max_image_bytes:
        raise RequestValidationError(
            f"The image exceeds the {max_image_bytes // (1024 * 1024)} MB file limit."
        )

    try:
        probe = Image.open(io.BytesIO(payload))
        image_format = (probe.format or "").upper()
        width, height = probe.size
        if width * height > 25_000_000:
            raise RequestValidationError(
                "The image contains too many pixels. Resize it below 25 megapixels."
            )
        probe.verify()
        if image_format not in ALLOWED_IMAGE_FORMATS:
            formats = ", ".join(sorted(ALLOWED_IMAGE_FORMATS))
            raise RequestValidationError(f"Use one of these image formats: {formats}.")
        image = Image.open(io.BytesIO(payload)).convert("RGB")
        image.load()
    except RequestValidationError:
        raise
    except (UnidentifiedImageError, Image.DecompressionBombError, OSError) as exc:
        raise RequestValidationError(
            "The file is not a readable JPG, PNG, or WebP image."
        ) from exc

    width, height = image.size
    if min(width, height) < 96:
        raise RequestValidationError(
            "The image is too small. Use at least 96 × 96 pixels."
        )
    return image, filename, image_format


class AnalysisService:
    def __init__(
        self,
        model_mode: str,
        model_name: str,
        weather_timeout_seconds: float,
        max_image_bytes: int = 8 * 1024 * 1024,
        classifier: CropClassifier | None = None,
        weather_client: WeatherClient | None = None,
    ) -> None:
        self.classifier = classifier or CropClassifier(model_mode, model_name)
        self.weather_client = weather_client or WeatherClient(weather_timeout_seconds)
        self.max_image_bytes = max_image_bytes

    def status(self) -> dict[str, Any]:
        return self.classifier.status()

    def analyse(
        self, upload: FileStorage, fields: dict[str, Any]
    ) -> tuple[dict[str, Any], str]:
        image, filename, image_format = _read_image(upload, self.max_image_bytes)
        crop_hint = str(fields.get("crop", "")).strip()
        if crop_hint and crop_hint not in SUPPORTED_CROPS:
            raise RequestValidationError("Select a crop from the supported crop list.")

        location = str(fields.get("location", "")).strip()[:120]
        soil = {
            "ph": _optional_number(fields.get("soil_ph"), "Soil pH", 0, 14),
            "moisture_pct": _optional_number(
                fields.get("soil_moisture"), "Soil moisture", 0, 100
            ),
        }

        quality = assess_image_quality(image)
        classification = self.classifier.classify(
            image=image,
            crop_hint=crop_hint,
            demo_scenario=str(fields.get("demo_scenario", "")).strip() or None,
        )
        advisory = advisory_for(classification["disease"], classification["healthy"])
        weather = self.weather_client.lookup(
            location=location,
            latitude=fields.get("latitude"),
            longitude=fields.get("longitude"),
            enabled=_truthy(fields.get("weather_enabled"), default=True),
        )
        warning = assess_early_warning(classification, advisory, weather, soil)

        warnings = [*classification.get("warnings", []), *quality.get("warnings", [])]
        generated_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
        result: dict[str, Any] = {
            "id": str(uuid.uuid4()),
            "generated_at": generated_at,
            "diagnosis": {
                "status": "healthy"
                if classification["healthy"]
                else "possible_disease",
                "crop": classification["crop"],
                "disease": classification["disease"],
                "confidence": classification["confidence"],
                "confidence_is_simulated": classification["confidence_is_simulated"],
                "source": classification["source"],
                "model_name": classification["model_name"],
                "alternatives": classification["alternatives"],
                "summary": advisory["summary"],
                "actions": advisory["actions"],
                "limitation": classification["limitation"],
            },
            "image_quality": quality,
            "weather": weather,
            "soil": {
                "status": "provided"
                if any(value is not None for value in soil.values())
                else "not_provided",
                "ph": soil["ph"],
                "moisture_pct": soil["moisture_pct"],
                "source": "user_or_sensor_input"
                if any(value is not None for value in soil.values())
                else None,
                "note": "Soil values are never inferred from the photograph.",
            },
            "early_warning": warning,
            "capture": {
                "filename": filename,
                "format": image_format,
                "location_label": location,
            },
            "warnings": warnings,
            "disclaimer": (
                "Prototype screening only. Confirm important decisions with a local agriculture "
                "officer, agronomist, or plant diagnostic laboratory."
            ),
        }
        if classification.get("model_error"):
            result["diagnosis"]["model_error"] = classification["model_error"]
        return result, filename
