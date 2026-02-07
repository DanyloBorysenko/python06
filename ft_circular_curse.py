from alchemy.grimoire import record_spell, validate_ingredients

if __name__ == "__main__":
    print("=== Circular Curse Breaking ===")
    print()

    print("Testing ingredient validation:")
    valid_ings = "fire air"
    invalid_ingrs = "dragon scales"
    print(f"validate_ingredients(\"{valid_ings}\"): "
          f"{validate_ingredients(valid_ings)}")
    print(f"validate_ingredients(\"{invalid_ingrs}\"): "
          f"{validate_ingredients(invalid_ingrs)}")

    print("\nTesting spell recording with validation:")
    spell = "Fireball"
    valid_ings = "fire air"
    spell_res = record_spell(spell, valid_ings)
    print(f"record_spell(\"{spell}\", \"{valid_ings}\"): "
          f"{spell_res}")

    spell = "Dark Magic"
    invalid_ingrs = "shadow"
    spell_res = record_spell(spell, invalid_ingrs)
    print(f"record_spell(\"{spell}\", \"{invalid_ingrs}\"): "
          f"{spell_res}")

    print("\nTesting late import technique:")
    spell = "Lightning"
    valid_ingrs = "air"
    spell_res = record_spell(spell, valid_ingrs)
    print(f"record_spell(\"{spell}\", \"{valid_ingrs}\"): {spell_res}")
    spell = "Dark Magic"
    invalid_ingrs = "shadow"
    spell_res = record_spell(spell, invalid_ingrs)
    print(f"record_spell(\"{spell}\", \"{invalid_ingrs}\"): "
          f"{spell_res}")
    print()

    print("Circular dependency curse avoided using late imports!")
    print("All spells processed safely!")
