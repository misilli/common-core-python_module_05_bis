from .dark_spellbook import dark_spell_allowed_ingredients


def dark_validate_ingredients(ingredients: str) -> str:
    allowed = dark_spell_allowed_ingredients()
    lowered = ingredients.lower()
    if any(word in lowered for word in allowed):
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
