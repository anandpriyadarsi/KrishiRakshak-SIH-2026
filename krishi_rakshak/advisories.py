"""Supported crops and conservative, expert-reviewable advisory content."""

from __future__ import annotations

from copy import deepcopy
from typing import Any

SUPPORTED_CROPS = (
    "Apple",
    "Blueberry",
    "Cherry (incl. sour)",
    "Corn (Maize)",
    "Grape",
    "Orange",
    "Peach",
    "Pepper (Bell)",
    "Potato",
    "Raspberry",
    "Soybean",
    "Squash",
    "Strawberry",
    "Tomato",
)


HEALTHY_PROFILE: dict[str, Any] = {
    "category": "healthy",
    "summary": (
        "No disease class was detected with the strongest model score. Keep scouting: "
        "one photograph cannot rule out every disease, pest, or nutrient problem."
    ),
    "actions": [
        "Inspect new and lower leaves every week for spots, curling, webbing, or yellowing.",
        "Water near the soil in the morning and avoid keeping foliage wet overnight.",
        "Remove weeds and crop debris that may shelter insects or pathogens.",
    ],
    "weather_sensitivity": "monitor",
    "pest_signal": "Routine scouting",
}


DISEASE_PROFILES: list[tuple[str, dict[str, Any]]] = [
    (
        "greening",
        {
            "category": "bacterial",
            "summary": (
                "The visual pattern is consistent with citrus greening (HLB), a serious "
                "disease spread by psyllids. A laboratory or field expert must confirm it."
            ),
            "actions": [
                "Mark the suspected tree and contact the local horticulture or extension office promptly.",
                "Inspect nearby citrus for blotchy mottling and psyllid activity.",
                "Do not move planting material from a suspected infected tree.",
            ],
            "weather_sensitivity": "vector",
            "pest_signal": "Asian citrus psyllid watch",
        },
    ),
    (
        "mite",
        {
            "category": "pest",
            "summary": "The pattern is consistent with spider-mite feeding damage.",
            "actions": [
                "Check leaf undersides for fine webbing and moving mites with a hand lens.",
                "Reduce crop water stress and remove heavily affected leaves where practical.",
                "Ask a local expert about biological control or a crop-approved miticide if confirmed.",
            ],
            "weather_sensitivity": "hot_dry",
            "pest_signal": "Spider-mite watch",
        },
    ),
    (
        "mosaic",
        {
            "category": "viral",
            "summary": "The mottled pattern is consistent with a mosaic virus; image evidence alone is not confirmation.",
            "actions": [
                "Isolate or mark the suspected plant and avoid handling healthy plants immediately afterward.",
                "Disinfect tools and check for aphids or other sap-feeding insect vectors.",
                "Use certified disease-free seed or planting material in future cycles.",
            ],
            "weather_sensitivity": "vector",
            "pest_signal": "Aphid/vector watch",
        },
    ),
    (
        "curl",
        {
            "category": "viral",
            "summary": "Leaf curling may match a viral leaf-curl disease, but pests and abiotic stress can look similar.",
            "actions": [
                "Inspect leaf undersides for whiteflies and aphids.",
                "Separate severely affected plants while seeking local confirmation.",
                "Ask an extension worker about vector control and locally resistant varieties.",
            ],
            "weather_sensitivity": "vector",
            "pest_signal": "Whitefly and aphid watch",
        },
    ),
    (
        "bacterial",
        {
            "category": "bacterial",
            "summary": "The symptoms are consistent with a bacterial disease that can spread through splash and tools.",
            "actions": [
                "Avoid working among plants while the foliage is wet.",
                "Disinfect tools between plants and remove severely affected material.",
                "Confirm the disease locally before applying any bactericide or copper product.",
            ],
            "weather_sensitivity": "wet",
            "pest_signal": "Splash-spread disease watch",
        },
    ),
    (
        "rust",
        {
            "category": "fungal",
            "summary": "The visual symptoms are consistent with a rust disease, which often spreads under humid conditions.",
            "actions": [
                "Remove heavily affected leaves where practical; do not add them to an open compost pile.",
                "Improve spacing and airflow and avoid overhead irrigation.",
                "Confirm the crop and rust species before choosing any fungicide.",
            ],
            "weather_sensitivity": "humid",
            "pest_signal": "Fungal spread watch",
        },
    ),
    (
        "blight",
        {
            "category": "fungal_like",
            "summary": "The photo is consistent with a blight symptom class. Some blights can spread quickly in wet weather.",
            "actions": [
                "Mark and isolate visibly affected plants or leaves and inspect nearby plants.",
                "Avoid overhead irrigation and improve drainage and airflow.",
                "Seek local confirmation promptly, especially if lesions are expanding within 24–48 hours.",
            ],
            "weather_sensitivity": "wet",
            "pest_signal": "Rapid lesion-spread watch",
        },
    ),
    (
        "scab",
        {
            "category": "fungal",
            "summary": "The lesions are consistent with scab, a fungal disease affecting leaves and fruit.",
            "actions": [
                "Remove fallen infected leaves or fruit that can carry spores.",
                "Prune for airflow and reduce long periods of leaf wetness.",
                "Ask a local horticulture expert about a crop- and stage-appropriate control programme.",
            ],
            "weather_sensitivity": "wet",
            "pest_signal": "Fungal spread watch",
        },
    ),
    (
        "mildew",
        {
            "category": "fungal",
            "summary": "White or grey patches may be consistent with a mildew disease.",
            "actions": [
                "Increase spacing, airflow, and sunlight around crowded foliage.",
                "Water at the base and avoid unnecessary leaf wetness.",
                "Confirm whether it is powdery or downy mildew before selecting treatment.",
            ],
            "weather_sensitivity": "humid",
            "pest_signal": "Mildew spread watch",
        },
    ),
    (
        "mold",
        {
            "category": "fungal",
            "summary": "The symptoms are consistent with leaf mold, often associated with humid, poorly ventilated conditions.",
            "actions": [
                "Increase ventilation and reduce prolonged humidity around leaves.",
                "Remove heavily affected leaves without spreading spores.",
                "Confirm locally before using a crop protection product.",
            ],
            "weather_sensitivity": "humid",
            "pest_signal": "Leaf-mold spread watch",
        },
    ),
    (
        "rot",
        {
            "category": "disease",
            "summary": "The visible symptoms are consistent with a rot disease, which can worsen under wet or waterlogged conditions.",
            "actions": [
                "Remove affected fruit, roots, or plant parts and keep them away from healthy material.",
                "Improve drainage and avoid waterlogging.",
                "Ask a local expert to distinguish fungal from bacterial causes before treatment.",
            ],
            "weather_sensitivity": "wet",
            "pest_signal": "Rot progression watch",
        },
    ),
    (
        "spot",
        {
            "category": "disease",
            "summary": "The lesions are consistent with a leaf-spot class, which may have fungal or bacterial causes.",
            "actions": [
                "Photograph both sides of affected leaves and monitor whether spots enlarge.",
                "Avoid splash irrigation and handling wet foliage.",
                "Get the pathogen confirmed before applying treatment.",
            ],
            "weather_sensitivity": "wet",
            "pest_signal": "Leaf-spot spread watch",
        },
    ),
]


DEFAULT_PROFILE: dict[str, Any] = {
    "category": "unknown",
    "summary": (
        "The model found a non-healthy visual class, but this prototype has no specific "
        "reviewed advisory for it yet."
    ),
    "actions": [
        "Mark the affected plant and compare symptoms on several leaves.",
        "Avoid moving affected plant material between fields.",
        "Ask a local agriculture officer or plant pathologist to confirm the cause.",
    ],
    "weather_sensitivity": "monitor",
    "pest_signal": "General field scouting",
}


def advisory_for(disease: str, healthy: bool) -> dict[str, Any]:
    """Return a copy so request-specific additions cannot mutate shared data."""

    if healthy:
        return deepcopy(HEALTHY_PROFILE)
    normalised = disease.casefold()
    for keyword, profile in DISEASE_PROFILES:
        if keyword in normalised:
            return deepcopy(profile)
    return deepcopy(DEFAULT_PROFILE)
