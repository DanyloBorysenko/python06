def method_1() -> str:
    import alchemy.elements
    return f"alchemy.elements.create_fire(): {alchemy.elements.create_fire()}"


def method_2() -> str:
    from alchemy.elements import create_water
    return f"create_water(): {create_water()}"


def method_3() -> str:
    from alchemy.potions import healing_potion as heal
    return (f"heal(): {heal()}")


def method_4() -> str:
    from alchemy.elements import create_earth, create_fire
    from alchemy.potions import strength_potion
    return (f"create_earth(): {create_earth()}\n"
            f"create_fire(): {create_fire()}\n"
            f"strength_potion(): {strength_potion()}")


if __name__ == "__main__":
    print("=== Import Transmutation Mastery ===")
    print()

    print("Method 1 - Full module import:")
    print(f"{method_1()}")
    print()

    print("Method 2 - Specific function import:")
    print(f"{method_2()}")
    print()

    print("Method 3 - Aliased import:")
    print(f"{method_3()}")
    print()

    print("Method 4 - Multiple imports:")
    print(f"{method_4()}")

    print("\nAll import transmutation methods mastered!")
