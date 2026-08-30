"""Crop-disease classifier with explicit real and simulated execution modes."""

from __future__ import annotations

import re
import threading
from dataclasses import dataclass
from typing import Any

VALID_MODEL_MODES = {"demo", "auto", "real"}


class ModelUnavailableError(RuntimeError):
    """Raised when real inference was requested but cannot run."""


@dataclass(frozen=True)
class DemoScenario:
    crop: str
    disease: str
    healthy: bool
    confidence: float
    alternatives: tuple[tuple[str, float], ...]


DEMO_SCENARIOS: dict[str, DemoScenario] = {
    "healthy": DemoScenario(
        crop="Tomato",
        disease="Healthy",
        healthy=True,
        confidence=94.0,
        alternatives=(("Tomato — Early blight", 3.5), ("Tomato — Leaf mold", 1.2)),
    ),
    "early_blight": DemoScenario(
        crop="Tomato",
        disease="Early blight",
        healthy=False,
        confidence=87.0,
        alternatives=(
            ("Tomato — Septoria leaf spot", 7.0),
            ("Tomato — Target spot", 3.4),
        ),
    ),
    "late_blight": DemoScenario(
        crop="Potato",
        disease="Late blight",
        healthy=False,
        confidence=84.0,
        alternatives=(("Potato — Early blight", 9.0), ("Potato — Healthy", 4.2)),
    ),
    "bacterial_spot": DemoScenario(
        crop="Pepper (Bell)",
        disease="Bacterial spot",
        healthy=False,
        confidence=82.0,
        alternatives=(
            ("Pepper (Bell) — Healthy", 10.0),
            ("Tomato — Bacterial spot", 4.0),
        ),
    ),
    "leaf_curl": DemoScenario(
        crop="Tomato",
        disease="Tomato yellow leaf curl virus",
        healthy=False,
        confidence=89.0,
        alternatives=(("Tomato — Mosaic virus", 5.0), ("Tomato — Healthy", 2.8)),
    ),
}


CROP_ALIASES = {
    "cherry (including sour)": "Cherry (incl. sour)",
    "corn (maize)": "Corn (Maize)",
    "pepper, bell": "Pepper (Bell)",
    "pepper bell": "Pepper (Bell)",
}


def _clean_words(value: str) -> str:
    value = value.replace("_", " ")
    value = re.sub(r"\s+", " ", value)
    return value.strip(" ,")


def humanise_label(label: str) -> tuple[str, str, bool]:
    """Convert a PlantVillage label into crop, disease, and healthy flag."""

    crop_raw, separator, disease_raw = label.partition("___")
    if not separator:
        crop_raw, disease_raw = "Unknown crop", label

    crop = _clean_words(crop_raw)
    crop = CROP_ALIASES.get(crop.casefold(), crop)

    disease = _clean_words(disease_raw)
    healthy = disease.casefold() == "healthy" or disease.casefold().endswith(" healthy")
    if healthy:
        disease = "Healthy"
    else:
        disease = disease[:1].upper() + disease[1:]
    return crop or "Unknown crop", disease or "Unknown condition", healthy


def _display_alternative(label: str, score: float) -> dict[str, Any]:
    crop, disease, _ = humanise_label(label)
    return {
        "label": f"{crop} — {disease}",
        "confidence": round(float(score) * 100.0, 1),
    }


class CropClassifier:
    """Lazily loads the optional Transformers pipeline only when needed."""

    def __init__(self, mode: str, model_name: str) -> None:
        mode = mode.strip().lower()
        if mode not in VALID_MODEL_MODES:
            choices = ", ".join(sorted(VALID_MODEL_MODES))
            raise ValueError(f"KRISHI_MODEL_MODE must be one of: {choices}.")
        self.mode = mode
        self.model_name = model_name
        self._pipeline: Any = None
        self._load_attempted = False
        self._load_error: str | None = None
        self._lock = threading.Lock()

    def status(self) -> dict[str, Any]:
        if self.mode == "demo":
            active = "demo"
            message = "Transparent scenario simulation is active; the image is not classified."
        elif self._pipeline is not None:
            active = "real"
            message = "The PlantVillage image-classification model is loaded."
        elif self._load_attempted and self._load_error:
            active = "demo_fallback" if self.mode == "auto" else "unavailable"
            message = self._load_error
        else:
            active = "pending"
            message = "The real model will be loaded on the first analysis request."
        return {
            "requested_mode": self.mode,
            "active_mode": active,
            "model_name": self.model_name,
            "message": message,
        }

    def _load_pipeline(self) -> Any:
        with self._lock:
            if self._pipeline is not None:
                return self._pipeline
            if self._load_attempted:
                return None
            self._load_attempted = True
            try:
                from transformers import pipeline

                self._pipeline = pipeline(
                    "image-classification",
                    model=self.model_name,
                    device=-1,
                )
            except Exception as exc:  # noqa: BLE001 - optional stack raises many error types
                self._load_error = (
                    f"Real model unavailable ({type(exc).__name__}). "
                    "Install requirements-ml.txt and ensure the model is cached or reachable."
                )
                self._pipeline = None
            return self._pipeline

    def classify(
        self,
        image: Any,
        crop_hint: str,
        demo_scenario: str | None,
    ) -> dict[str, Any]:
        if self.mode == "demo":
            return self._demo_result(crop_hint, demo_scenario)

        classifier = self._load_pipeline()
        if classifier is None:
            if self.mode == "auto":
                result = self._demo_result(crop_hint, demo_scenario)
                result["warnings"].append(
                    "The real model could not load, so this result is a labelled simulation."
                )
                result["model_error"] = self._load_error
                result["source"] = "demo_fallback"
                return result
            raise ModelUnavailableError(
                self._load_error
                or "Real inference is unavailable. Install requirements-ml.txt and retry."
            )

        try:
            predictions = classifier(image, top_k=3)
        except Exception as exc:
            raise ModelUnavailableError(
                f"The model could not analyse this image ({type(exc).__name__})."
            ) from exc

        if not predictions:
            raise ModelUnavailableError("The model returned no classification result.")

        top = predictions[0]
        crop, disease, healthy = humanise_label(str(top["label"]))
        confidence = round(float(top["score"]) * 100.0, 1)
        warnings: list[str] = []
        if crop_hint and crop.casefold() != crop_hint.casefold():
            warnings.append(
                f"Selected crop was {crop_hint}, while the image model predicted {crop}. "
                "Retake a close, well-lit leaf photo if this is unexpected."
            )
        if confidence < 55:
            warnings.append(
                "Model confidence is low. Treat this as uncertain and retake the photo before acting."
            )

        return {
            "crop": crop,
            "disease": disease,
            "healthy": healthy,
            "confidence": confidence,
            "confidence_is_simulated": False,
            "alternatives": [
                _display_alternative(str(item["label"]), float(item["score"]))
                for item in predictions[1:]
            ],
            "source": "real_model",
            "model_name": self.model_name,
            "warnings": warnings,
            "limitation": (
                "Research prototype trained on PlantVillage-style images; it is not a "
                "replacement for an agronomist or laboratory diagnosis."
            ),
        }

    def _demo_result(self, crop_hint: str, scenario_name: str | None) -> dict[str, Any]:
        scenario_key = (scenario_name or "early_blight").strip().lower()
        if scenario_key not in DEMO_SCENARIOS:
            choices = ", ".join(sorted(DEMO_SCENARIOS))
            raise ValueError(f"Unknown demo scenario. Choose one of: {choices}.")
        scenario = DEMO_SCENARIOS[scenario_key]
        crop = scenario.crop
        alternatives = [
            {"label": label, "confidence": confidence}
            for label, confidence in scenario.alternatives
        ]
        warnings = [
            "Demo mode is active: this scenario is simulated and is not inferred from the uploaded image."
        ]
        if crop_hint and crop_hint.casefold() != scenario.crop.casefold():
            warnings.append(
                f"The selected demo scenario uses {scenario.crop}; the selected crop {crop_hint} "
                "was not used for the simulated diagnosis."
            )
        return {
            "crop": crop,
            "disease": scenario.disease,
            "healthy": scenario.healthy,
            "confidence": scenario.confidence,
            "confidence_is_simulated": True,
            "alternatives": alternatives,
            "source": "demo",
            "model_name": self.model_name,
            "warnings": warnings,
            "limitation": (
                "Use demo mode only to present the application flow. Enable real mode for image inference."
            ),
        }
