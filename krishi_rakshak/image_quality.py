"""Low-cost image validation and capture-quality checks."""

from __future__ import annotations

from typing import Any

from PIL import Image, ImageFilter, ImageStat


def assess_image_quality(image: Image.Image) -> dict[str, Any]:
    """Return observable quality signals without claiming disease inference."""

    width, height = image.size
    sample = image.convert("L")
    sample.thumbnail((512, 512))
    statistics = ImageStat.Stat(sample)
    brightness = float(statistics.mean[0])
    contrast = float(statistics.stddev[0])
    edge_strength = float(ImageStat.Stat(sample.filter(ImageFilter.FIND_EDGES)).mean[0])

    warnings: list[str] = []
    score = 100
    if min(width, height) < 224:
        warnings.append("The image is small; use at least 224 × 224 pixels.")
        score -= 25
    if brightness < 35:
        warnings.append("The image is very dark; retake it in natural light.")
        score -= 25
    elif brightness > 225:
        warnings.append("The image is overexposed; reduce glare and retake it.")
        score -= 20
    if contrast < 18:
        warnings.append(
            "The image has low contrast; keep one leaf in focus against a plain background."
        )
        score -= 20
    if edge_strength < 5:
        warnings.append(
            "The image may be blurred; hold the camera steady and focus on the symptoms."
        )
        score -= 20
    if width / max(height, 1) > 4 or height / max(width, 1) > 4:
        warnings.append(
            "The image is unusually narrow; fill the frame with the affected leaf."
        )
        score -= 10

    score = max(0, score)
    if score >= 80:
        label = "good"
    elif score >= 55:
        label = "usable"
    else:
        label = "retake_recommended"

    return {
        "label": label,
        "score": score,
        "width": width,
        "height": height,
        "brightness": round(brightness, 1),
        "contrast": round(contrast, 1),
        "edge_strength": round(edge_strength, 1),
        "warnings": warnings,
    }
