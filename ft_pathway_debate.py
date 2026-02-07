from alchemy.transmutation import (
    lead_to_gold,
    stone_to_gem,
    elixir_of_life,
    philosophers_stone,
)


if __name__ == "__main__":
    print("=== Pathway Debate Mastery ===")

    print("\nTesting Absolute Imports (from basic.py):\n")
    print(f"lead_to_gold(): {lead_to_gold()}")
    print(f"stone_to_gem(): {stone_to_gem()}")

    print("\nTesting Relative Imports (from advanced.py):\n")
    print(f"philosophers_stone(): "
          f"{philosophers_stone()}")
    print(f"elixir_of_life(): {elixir_of_life()}")

    print("\nTesting Package Access:")
    print(f"alchemy.transmutation.lead_to_gold(): "
          f"{lead_to_gold()}")
    print(f"alchemy.transmutation.philosophers_stone(): "
          f"{philosophers_stone()}")

    print("\nBoth pathways work! Absolute: clear, Relative: concise")
