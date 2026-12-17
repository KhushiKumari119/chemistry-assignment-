
AUFBAU_ORDER = [
    (1, "s", 2),
    (2, "s", 2),
    (2, "p", 6),
    (3, "s", 2),
    (3, "p", 6),
    (4, "s", 2),
    (3, "d", 10),
    (4, "p", 6),
    (5, "s", 2),
    (4, "d", 10),
    (5, "p", 6),
    (6, "s", 2),
    (4, "f", 14),
    (5, "d", 10),
    (6, "p", 6),
    (7, "s", 2),
    (5, "f", 14),
    (6, "d", 10),
    (7, "p", 6),
]

FIRST_20_ELEMENTS = {
    1: ("H", "Hydrogen"),
    2: ("He", "Helium"),
    3: ("Li", "Lithium"),
    4: ("Be", "Beryllium"),
    5: ("B", "Boron"),
    6: ("C", "Carbon"),
    7: ("N", "Nitrogen"),
    8: ("O", "Oxygen"),
    9: ("F", "Fluorine"),
    10: ("Ne", "Neon"),
    11: ("Na", "Sodium"),
    12: ("Mg", "Magnesium"),
    13: ("Al", "Aluminum"),
    14: ("Si", "Silicon"),
    15: ("P", "Phosphorus"),
    16: ("S", "Sulfur"),
    17: ("Cl", "Chlorine"),
    18: ("Ar", "Argon"),
    19: ("K", "Potassium"),
    20: ("Ca", "Calcium"),
}

SUPERSCRIPTS = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def format_superscript(num: int) -> str:
    return str(num).translate(SUPERSCRIPTS)


def get_electronic_configuration(z: int):
    """
    Computes the Aufbau electronic configuration for atomic number z (1 to 118).
    Returns:
        config_str (str): Formatted configuration like '1s² 2s² 2p⁶'
        subshells (list): List of tuples (n, subshell, electrons) that received >0 electrons
        last_subshell (tuple): (n, subshell, electrons) of the last filled subshell
    """
    remaining = z
    subshells = []

    for n, sub, cap in AUFBAU_ORDER:
        if remaining <= 0:
            break
        placed = min(remaining, cap)
        subshells.append((n, sub, placed))
        remaining -= placed

    config_str = " ".join(f"{n}{sub}{format_superscript(e)}" for n, sub, e in subshells)
    last_subshell = subshells[-1]
    return config_str, subshells, last_subshell


def get_period_and_block(z: int, subshells: list, last_subshell: tuple):
    """
    Determines the period (1-7) and block ('s', 'p', 'd', 'f') of the element.
    Special case: Helium (Z=2) has 1s² configuration, so it belongs to Period 1, s-block.
    """
    if z == 2:
        return 1, "s"

    block = last_subshell[1]
    # Period corresponds to the highest principal quantum number (n) occupied
    period = max(n for n, _, _ in subshells)
    return period, block


def get_valence_electrons(z: int, block: str, subshells: list) -> int:
    """
    Calculates valence electrons:
    - For s-block and p-block elements: sum of electrons in the outermost shell (highest n).
      (For Helium Z=2, 1s² -> 2 valence electrons).
    - For d-block (transition) elements: electrons in outermost ns plus (n-1)d subshell.
    - For f-block (inner-transition) elements: outermost ns electrons (commonly counted as 2).
    """
    if z == 2:
        return 2

    highest_n = max(n for n, _, _ in subshells)
    outer_n_electrons = sum(e for n, _, e in subshells if n == highest_n)

    if block in ("s", "p"):
        return outer_n_electrons
    elif block == "d":
        inner_d_electrons = sum(
            e for n, sub, e in subshells if n == highest_n - 1 and sub == "d"
        )
        return outer_n_electrons + inner_d_electrons
    elif block == "f":
        return outer_n_electrons
    return outer_n_electrons


def classify_element(block: str) -> str:
    """
    Classifies element as:
    - Representative element (s-block and p-block)
    - Transition element (d-block)
    - Inner-transition element (f-block)
    """
    if block in ("s", "p"):
        return "Representative Element (Main-Group)"
    elif block == "d":
        return "Transition Element"
    elif block == "f":
        return "Inner-Transition Element"
    return "Unknown"


def analyze_element(z: int):
    config_str, subshells, last_subshell = get_electronic_configuration(z)
    period, block = get_period_and_block(z, subshells, last_subshell)
    valence = get_valence_electrons(z, block, subshells)
    category = classify_element(block)

    name_info = f" ({FIRST_20_ELEMENTS[z][1]} - {FIRST_20_ELEMENTS[z][0]})" if z in FIRST_20_ELEMENTS else ""
    print("\n" + "=" * 55)
    print(f"ELEMENT ANALYSIS FOR ATOMIC NUMBER Z = {z}{name_info}")
    print("=" * 55)
    print(f"Electronic Configuration : {config_str}")
    print(f"Period                   : {period}")
    print(f"Block                    : {block}-block")
    print(f"Valence Electrons        : {valence}")
    print(f"Classification           : {category}")
    print("=" * 55)


def display_first_20_database():
    print("\n" + "=" * 78)
    print("DATABASE OF FIRST 20 ELEMENTS (PERIODIC PROPERTIES)")
    print("=" * 78)
    print(f"{'Z':<4} {'Symbol':<8} {'Name':<12} {'Electronic Configuration':<26} {'Valence e⁻':<10}")
    print("-" * 78)

    for z in range(1, 21):
        symbol, name = FIRST_20_ELEMENTS[z]
        config_str, _, _ = get_electronic_configuration(z)
        subshells = get_electronic_configuration(z)[1]
        last_sub = get_electronic_configuration(z)[2]
        _, block = get_period_and_block(z, subshells, last_sub)
        valence = get_valence_electrons(z, block, subshells)
        print(f"{z:<4} {symbol:<8} {name:<12} {config_str:<26} {valence:<10}")

    print("=" * 78)


def main():
    while True:
        print("\n--- Electronic Configuration & Periodic Properties Calculator ---")
        print("1. Analyze an element by Atomic Number (Z)")
        print("2. Display First 20 Elements Database")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == "1":
            try:
                z = int(input("Enter atomic number (1 to 118): ").strip())
                if 1 <= z <= 118:
                    analyze_element(z)
                else:
                    print("Please enter a valid atomic number between 1 and 118.")
            except ValueError:
                print("Invalid input. Please enter an integer.")
        elif choice == "2":
            display_first_20_database()
        elif choice == "3":
            print("Exiting calculator. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
