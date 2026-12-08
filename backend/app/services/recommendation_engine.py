"""Deterministic, general skincare guidance. Not a medical diagnosis."""

from typing import Any

DISCLAIMER = (
    "General skincare guidance only. Dermaverse does not diagnose or treat medical conditions. "
    "Introduce new products one at a time, patch test, and stop use if irritation occurs. "
    "See a qualified clinician for persistent or worsening skin concerns."
)

BASE_ROUTINES: dict[str, dict[str, list[dict[str, str]]]] = {
    "dry": {
        "morning": [
            {"name": "Cream cleanser", "detail": "Cleanse without foam or scrubbing."},
            {"name": "Hydrating layer", "detail": "Apply a hyaluronic-acid serum to damp skin."},
            {"name": "Moisturiser", "detail": "Choose one with ceramides to support the skin barrier."},
            {"name": "Broad-spectrum SPF 30+", "detail": "Apply as the final morning step."},
        ],
        "night": [
            {"name": "Gentle cleanse", "detail": "Remove the day's sunscreen with a mild cleanser."},
            {"name": "Moisturiser", "detail": "Use a richer cream than in the morning."},
        ],
    },
    "oily": {
        "morning": [
            {"name": "Gel cleanser", "detail": "Wash without over-stripping."},
            {"name": "Lightweight moisturiser", "detail": "Use an oil-free, non-comedogenic lotion."},
            {"name": "Broad-spectrum SPF 30+", "detail": "Choose a non-greasy formula."},
        ],
        "night": [
            {"name": "Double cleanse", "detail": "Remove sunscreen first, then cleanse gently."},
            {"name": "Balancing serum", "detail": "Look for niacinamide to support oil balance."},
            {"name": "Lightweight moisturiser", "detail": "Keep the barrier hydrated."},
        ],
    },
    "combination": {
        "morning": [
            {"name": "Balancing cleanser", "detail": "Cleanse without tightening the cheeks."},
            {"name": "Moisturiser", "detail": "Use a light lotion and add extra cream on dry areas."},
            {"name": "Broad-spectrum SPF 30+", "detail": "Apply evenly across the face."},
        ],
        "night": [
            {"name": "Gentle cleanse", "detail": "Remove sunscreen and daily buildup."},
            {"name": "Targeted moisturiser", "detail": "Use a richer cream only where skin feels dry."},
        ],
    },
    "normal": {
        "morning": [
            {"name": "Mild cleanser", "detail": "A simple, fragrance-free wash is enough."},
            {"name": "Moisturiser", "detail": "Keep the skin comfortable and hydrated."},
            {"name": "Broad-spectrum SPF 30+", "detail": "Daily protection is the most useful step."},
        ],
        "night": [
            {"name": "Gentle cleanse", "detail": "Wash away sunscreen and pollution."},
            {"name": "Moisturiser", "detail": "Support the barrier while you sleep."},
        ],
    },
    "sensitive": {
        "morning": [
            {"name": "Fragrance-free cleanser", "detail": "Cleanse with lukewarm water only."},
            {"name": "Minimal moisturiser", "detail": "Choose a short ingredient list with ceramides."},
            {"name": "Mineral SPF 30+", "detail": "Zinc oxide or titanium dioxide is often better tolerated."},
        ],
        "night": [
            {"name": "Gentle cleanse", "detail": "Avoid foaming agents and washcloths."},
            {"name": "Moisturiser", "detail": "Apply a plain, fragrance-free cream."},
        ],
    },
    "unknown": {
        "morning": [
            {"name": "Gentle cleanser", "detail": "Start with a mild, fragrance-free wash."},
            {"name": "Moisturiser", "detail": "Use a simple, non-comedogenic moisturiser."},
            {"name": "Broad-spectrum SPF 30+", "detail": "Apply daily if tolerated."},
        ],
        "night": [
            {"name": "Gentle cleanse", "detail": "Remove sunscreen and daily buildup."},
            {"name": "Moisturiser", "detail": "Keep the routine simple while you learn your skin."},
        ],
    },
}

CONCERN_GUIDANCE: dict[str, dict[str, Any]] = {
    "acne": {
        "morning": {
            "name": "Breakout-friendly treatment",
            "detail": "Look for non-comedogenic products; benzoyl peroxide can help stubborn spots.",
            "tip": "Introduce every other day and avoid scrubbing.",
        },
        "night": {
            "name": "Targeted care",
            "detail": "Adapalene or salicylic acid may help; use one active at a time.",
            "tip": "Moisturise if you feel tight or flaky.",
        },
        "ingredients": ["niacinamide", "salicylic acid", "benzoyl peroxide", "non-comedogenic moisturisers"],
        "products": ["Oil-free gel cleanser", "Non-comedogenic moisturiser", "Lightweight SPF 30+"],
    },
    "dark_spots": {
        "morning": {
            "name": "Tone-supporting step",
            "detail": "Vitamin C serum followed by broad-spectrum SPF 30+.",
            "tip": "Sun protection is essential for fading dark spots.",
        },
        "night": {
            "name": "Evening tone care",
            "detail": "Niacinamide or azelaic acid may support a more even tone.",
            "tip": "Introduce slowly if your skin is sensitive.",
        },
        "ingredients": ["vitamin C", "niacinamide", "azelaic acid", "broad-spectrum SPF 30+"],
        "products": ["Antioxidant serum", "Broad-spectrum SPF 30+", "Gentle moisturiser"],
    },
    "pigmentation": {
        "morning": {
            "name": "Antioxidant and SPF",
            "detail": "Vitamin C in the morning, then SPF 30+ every day.",
            "tip": "Reapply sunscreen during long sun exposure.",
        },
        "night": {
            "name": "Tone evening step",
            "detail": "Niacinamide can help with uneven tone.",
            "tip": "Patch test new actives first.",
        },
        "ingredients": ["vitamin C", "niacinamide", " SPF 30+"],
        "products": ["Vitamin C serum", "Mineral or chemical SPF 30+", "Barrier moisturiser"],
    },
    "dryness": {
        "ingredients": ["ceramides", "hyaluronic acid", "glycerin", "squalane"],
        "products": ["Cream cleanser", "Ceramide moisturiser", "Hydrating serum"],
    },
    "oiliness": {
        "ingredients": ["niacinamide", "salicylic acid", "lightweight gel moisturisers"],
        "products": ["Gel cleanser", "Oil-free moisturiser", "Matte SPF 30+"],
    },
    "sensitivity": {
        "morning": {"name": "Minimal morning care", "detail": "Fragrance-free moisturiser and mineral SPF.", "tip": "Fewer products are usually better."},
        "night": {"name": "Calm evening care", "detail": "Cleanse gently and moisturise; skip strong actives.", "tip": "Patch test every new product."},
        "ingredients": ["ceramides", "panthenol", "zinc oxide"],
        "products": ["Fragrance-free cleanser", "Mineral SPF 30+", "Simple barrier cream"],
    },
    "redness": {
        "ingredients": ["azelaic acid", "niacinamide", "ceramides"],
        "products": ["Fragrance-free cleanser", "Mineral SPF 30+", "Calming moisturiser"],
    },
    "large_pores": {
        "ingredients": ["niacinamide", "salicylic acid", "retinoids"],
        "products": ["Gentle cleanser", "Niacinamide serum", "Lightweight moisturiser"],
    },
    "dullness": {
        "ingredients": ["vitamin C", "alpha hydroxy acids", " SPF 30+"],
        "products": ["Vitamin C serum", "Gentle exfoliating toner", "SPF 30+"],
    },
    "fine_lines": {
        "night": {
            "name": "Retinoid night",
            "detail": "A low-strength retinoid may improve the look of fine lines.",
            "tip": "Use pea-sized amount and moisturise; avoid during irritation.",
        },
        "ingredients": ["retinoids", "peptides", " SPF 30+"],
        "products": ["Broad-spectrum SPF 30+", "Night cream", "Gentle cleanser"],
    },
}


def _steps(rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    return [
        {"step": index, "name": row["name"], "detail": row["detail"], "tip": row.get("tip")}
        for index, row in enumerate(rows, start=1)
    ]


def build_recommendation(skin_type: str | None, concerns: list[str], evidence_basis: str) -> dict[str, Any]:
    """Return structured routines and guidance from explicit inputs."""
    skin_key = (skin_type or "unknown").strip().lower()
    if skin_key not in BASE_ROUTINES:
        skin_key = "unknown"

    morning = list(BASE_ROUTINES[skin_key]["morning"])
    night = list(BASE_ROUTINES[skin_key]["night"])
    ingredients: list[str] = []
    products: list[str] = []

    for concern in concerns:
        guidance = CONCERN_GUIDANCE.get(concern)
        if not guidance:
            continue
        if "morning" in guidance:
            morning.append(guidance["morning"])
        if "night" in guidance:
            night.append(guidance["night"])
        ingredients.extend(guidance.get("ingredients", []))
        products.extend(guidance.get("products", []))

    basis = (
        f"Based on your {evidence_basis}. Automated model results are pending, "
        "so these are general suggestions rather than image-derived findings."
    )

    return {
        "morning_routine": _steps(morning),
        "night_routine": _steps(night),
        "ingredients": list(dict.fromkeys(item.strip() for item in ingredients)),
        "products": list(dict.fromkeys(products)),
        "disclaimer": f"{basis} {DISCLAIMER}",
    }
