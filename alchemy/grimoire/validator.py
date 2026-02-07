from typing import List
# from .spellbook import record_spell


def validate_ingredients(ingredients: str) -> str:
    valid_ingrdts: List[str] = ["fire", "water", "earth", "air"]
    received_ingrdts: List[str] = ingredients.split()
    for ingredient in received_ingrdts:
        if ingredient not in valid_ingrdts:
            return f"{ingredients} - INVALID"
    return f"{ingredients} - VALID"


# def call_record_spell(spell_name, ingredients):
#     record_spell(spell_name, ingredients)
