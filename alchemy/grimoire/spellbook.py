# from .validator import validate_ingredients


def record_spell(spell_name: str, ingredients: str) -> str:
    from .validator import validate_ingredients

    validation_res: str = validate_ingredients(ingredients)
    if "INVALID" in validation_res:
        return f"Spell rejected: {spell_name} ({validation_res})"
    else:
        return f"Spell recorded: {spell_name} ({validation_res})"
