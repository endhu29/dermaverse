"""Reference catalogue of skin concerns.

These are definitions of known concern keys, not predictions or sample patient data.
"""

CONCERNS: list[dict[str, str]] = [
    {
        "key": "acne",
        "name": "Acne / breakouts",
        "description": "Visible whiteheads, blackheads, or inflamed bumps.",
        "category": "concern",
    },
    {
        "key": "dark_spots",
        "name": "Dark spots",
        "description": "Localised areas of darker pigmentation.",
        "category": "concern",
    },
    {
        "key": "pigmentation",
        "name": "Uneven pigmentation",
        "description": "Patchy or uneven tone across the face.",
        "category": "concern",
    },
    {
        "key": "dryness",
        "name": "Dryness",
        "description": "Tight, flaky, or rough-feeling skin.",
        "category": "concern",
    },
    {
        "key": "oiliness",
        "name": "Excess oil",
        "description": "Shiny skin or visible oil by midday.",
        "category": "concern",
    },
    {
        "key": "sensitivity",
        "name": "Sensitivity",
        "description": "Skin that easily stings or reacts to products.",
        "category": "concern",
    },
    {
        "key": "redness",
        "name": "Redness",
        "description": "Persistent or recurring visible redness.",
        "category": "concern",
    },
    {
        "key": "large_pores",
        "name": "Large pores",
        "description": "Pores that appear enlarged, especially on the T-zone.",
        "category": "concern",
    },
    {
        "key": "dullness",
        "name": "Dullness",
        "description": "Skin that looks tired or lacks even radiance.",
        "category": "concern",
    },
    {
        "key": "fine_lines",
        "name": "Fine lines",
        "description": "Fine surface lines, commonly around the eyes and mouth.",
        "category": "concern",
    },
]

SKIN_TYPES = ["dry", "oily", "combination", "normal", "sensitive", "unknown"]
