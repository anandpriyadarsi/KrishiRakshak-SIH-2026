"""Transparent multi-signal early-warning rules for the prototype."""

from __future__ import annotations

from typing import Any


def _number(value: Any) -> float | None:
    if value in (None, ""):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _max_number(values: Any) -> float | None:
    numbers = [_number(item) for item in (values or [])]
    clean = [item for item in numbers if item is not None]
    return max(clean) if clean else None


def assess_early_warning(
    classification: dict[str, Any],
    advisory: dict[str, Any],
    weather: dict[str, Any],
    soil: dict[str, float | None],
) -> dict[str, Any]:
    """Fuse image result, weather, and optional measured soil values.

    This is an explainable screening score, not a calibrated probability.
    """

    factors: list[dict[str, Any]] = []
    if classification["healthy"]:
        score = 12
        factors.append(
            {"label": "Image class is healthy", "impact": -8, "source": "image"}
        )
    else:
        score = 52
        factors.append(
            {"label": "Disease class detected", "impact": 32, "source": "image"}
        )

    if classification.get("source") in {"demo", "demo_fallback"}:
        factors.append(
            {
                "label": "Classification is simulated; score is demonstration-only",
                "impact": 0,
                "source": "system",
            }
        )

    sensitivity = advisory.get("weather_sensitivity", "monitor")
    current = weather.get("current") or {}
    forecast = weather.get("forecast") or {}
    if weather.get("status") == "live":
        humidity = _number(current.get("relative_humidity_pct"))
        precipitation = _number(current.get("precipitation_mm"))
        temperature = _number(current.get("temperature_c"))
        max_rain_chance = _max_number(forecast.get("precipitation_probability_max_pct"))
        rain_sum = _max_number(forecast.get("precipitation_sum_mm"))

        if sensitivity in {"wet", "humid"}:
            if humidity is not None and humidity >= 75:
                score += 12
                factors.append(
                    {
                        "label": f"High humidity ({humidity:.0f}%)",
                        "impact": 12,
                        "source": "weather",
                    }
                )
            if precipitation is not None and precipitation > 0:
                score += 7
                factors.append(
                    {
                        "label": "Current precipitation supports leaf wetness",
                        "impact": 7,
                        "source": "weather",
                    }
                )
            if max_rain_chance is not None and max_rain_chance >= 60:
                score += 9
                factors.append(
                    {
                        "label": f"Three-day rain probability reaches {max_rain_chance:.0f}%",
                        "impact": 9,
                        "source": "weather",
                    }
                )
            if rain_sum is not None and rain_sum >= 10:
                score += 5
                factors.append(
                    {
                        "label": "A wet forecast can extend disease-favouring conditions",
                        "impact": 5,
                        "source": "weather",
                    }
                )
        elif sensitivity == "hot_dry":
            if temperature is not None and temperature >= 28:
                score += 8
                factors.append(
                    {
                        "label": f"Warm conditions ({temperature:.1f} °C)",
                        "impact": 8,
                        "source": "weather",
                    }
                )
            if humidity is not None and humidity <= 45:
                score += 7
                factors.append(
                    {
                        "label": f"Dry air ({humidity:.0f}% humidity)",
                        "impact": 7,
                        "source": "weather",
                    }
                )
        elif sensitivity == "vector":
            if temperature is not None and 20 <= temperature <= 35:
                score += 6
                factors.append(
                    {
                        "label": "Temperature is compatible with active insect vectors",
                        "impact": 6,
                        "source": "weather",
                    }
                )
    else:
        factors.append(
            {
                "label": "Live weather was not available",
                "impact": 0,
                "source": "weather",
            }
        )

    ph = soil.get("ph")
    moisture = soil.get("moisture_pct")
    if ph is not None:
        if ph < 5.5 or ph > 7.8:
            score += 6
            factors.append(
                {
                    "label": f"Measured soil pH ({ph:g}) is outside a broad crop screening range",
                    "impact": 6,
                    "source": "soil",
                }
            )
        else:
            score -= 2
            factors.append(
                {
                    "label": "Measured soil pH is within a broad screening range",
                    "impact": -2,
                    "source": "soil",
                }
            )
    if moisture is not None:
        if moisture < 25 or moisture > 85:
            score += 8
            factors.append(
                {
                    "label": f"Measured soil moisture ({moisture:g}%) indicates possible stress",
                    "impact": 8,
                    "source": "soil",
                }
            )
        elif 35 <= moisture <= 75:
            score -= 2
            factors.append(
                {
                    "label": "Measured soil moisture is in a moderate range",
                    "impact": -2,
                    "source": "soil",
                }
            )

    score = max(0, min(100, round(score)))
    if score < 30:
        level = "low"
        priority = "Routine monitoring"
    elif score < 60:
        level = "moderate"
        priority = "Inspect within 48 hours"
    elif score < 80:
        level = "high"
        priority = "Confirm locally and act promptly"
    else:
        level = "critical"
        priority = "Urgent field verification"

    yield_level = "low" if score < 35 else "moderate" if score < 70 else "high"
    return {
        "score": score,
        "level": level,
        "priority": priority,
        "pest_signal": advisory.get("pest_signal", "General field scouting"),
        "factors": factors,
        "yield_risk": {
            "level": yield_level,
            "label": "Potential yield-loss pressure",
            "message": (
                "This is a triage indicator derived from the current risk score, not a crop-yield prediction. "
                "A real yield model needs crop stage, acreage, variety, management, and historical harvest data."
            ),
        },
        "method": "Explainable fusion rules v1",
        "disclaimer": "The score ranks follow-up urgency; it is not a probability of disease or loss.",
    }
