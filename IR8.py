
IR_FUNCTIONAL_GROUPS = [
    (
        3200,
        3600,
        "Alcohol / Phenol",
        "O–H stretch",
        "Strong, broad",
        "Broad band; hydrogen bonding widens the peak (free O–H often sharp near ~3600 cm⁻¹).",
    ),
    (
        3300,
        3500,
        "Amine (1° / 2°)",
        "N–H stretch",
        "Medium (1° shows doublet, 2° singlet)",
        "Often less broad than O–H; primary amines typically show two N–H bands.",
    ),
    (
        2850,
        3000,
        "Alkane",
        "sp³ C–H stretch",
        "Medium to strong",
        "Just below 3000 cm⁻¹; common in aliphatic hydrocarbon chains.",
    ),
    (
        3000,
        3100,
        "Alkene / Aromatic",
        "sp² C–H stretch",
        "Medium",
        "Just above 3000 cm⁻¹; often paired with C=C (~1600–1680 cm⁻¹) or aromatic ring bands.",
    ),
    (
        2100,
        2260,
        "Alkyne / Nitrile",
        "C≡C or C≡N stretch",
        "Weak to medium",
        "Triple-bond region; terminal alkynes also show a sharp ≡C–H stretch near ~3300 cm⁻¹.",
    ),
    (
        1680,
        1750,
        "Carbonyl (Ketone / Aldehyde / Ester / Acid)",
        "C=O stretch",
        "Very strong, sharp",
        "Prominent diagnostic peak around ~1700 cm⁻¹; exact position shifts with conjugation and ring strain.",
    ),
    (
        1600,
        1680,
        "Alkene / Conjugated C=C",
        "C=C stretch",
        "Weak to medium",
        "Double-bond region below carbonyls; stronger when conjugated or asymmetric.",
    ),
    (
        1000,
        1300,
        "Alcohol / Ether / Ester",
        "C–O stretch",
        "Strong",
        "Useful alongside O–H or C=O peaks to confirm oxygen-containing single bonds.",
    ),
]


def find_matching_groups(wavenumber: float):
    """Return all IR entries whose [min_wn, max_wn] range includes wavenumber."""
    matches = []
    for min_wn, max_wn, group, bond, shape, notes in IR_FUNCTIONAL_GROUPS:
        if min_wn <= wavenumber <= max_wn:
            matches.append(
                {
                    "range": f"{min_wn}–{max_wn} cm⁻¹",
                    "group": group,
                    "bond": bond,
                    "shape": shape,
                    "notes": notes,
                }
            )
    return matches


def display_reference_table():
    print("\n" + "=" * 92)
    print("IR SPECTROSCOPY REFERENCE RANGES")
    print("=" * 92)
    print(f"{'Range (cm⁻¹)':<16} {'Bond':<22} {'Functional Group':<28} {'Peak Shape'}")
    print("-" * 92)
    for min_wn, max_wn, group, bond, shape, _ in IR_FUNCTIONAL_GROUPS:
        print(f"{f'{min_wn}–{max_wn}':<16} {bond:<22} {group:<28} {shape}")
    print("=" * 92)


def identify_peak():
    try:
        wn = float(input("Enter IR peak wavenumber in cm⁻¹: ").strip())
        if wn <= 0:
            print("Please enter a positive wavenumber value.")
            return

        matches = find_matching_groups(wn)
        print(f"\n--- Analysis for {wn:.2f} cm⁻¹ ---")
        if not matches:
            print(
                "No primary functional group range matched in the current table "
                "(could be fingerprint region < 1000 cm⁻¹ or a specialized/shifted band)."
            )
            return

        for idx, m in enumerate(matches, start=1):
            print(f"{idx}. {m['group']} ({m['bond']}) — Range: {m['range']}")
            print(f"   Appearance : {m['shape']}")
            print(f"   Note       : {m['notes']}")
    except ValueError:
        print("Invalid input. Please enter a numeric wavenumber.")


def add_custom_range():
    try:
        min_wn = float(input("Enter minimum wavenumber (cm⁻¹): ").strip())
        max_wn = float(input("Enter maximum wavenumber (cm⁻¹): ").strip())
        if min_wn <= 0 or max_wn < min_wn:
            print("Invalid range. Ensure 0 < min <= max.")
            return

        group = input("Enter functional group name: ").strip()
        bond = input("Enter bond / vibration (e.g., C=O stretch): ").strip()
        shape = input("Enter peak intensity/shape (e.g., Strong, broad): ").strip() or "Variable"
        notes = input("Enter brief note (optional): ").strip() or "User-added range."

        if not group or not bond:
            print("Functional group and bond cannot be empty.")
            return

        IR_FUNCTIONAL_GROUPS.append((min_wn, max_wn, group, bond, shape, notes))
        print(f"Added {group} ({min_wn}–{max_wn} cm⁻¹) to the database.")
    except ValueError:
        print("Invalid numeric input.")


def main():
    while True:
        print("\n=== IR Functional Group Identification Menu ===")
        print("1. Identify probable functional group(s) from wavenumber (cm⁻¹)")
        print("2. View IR reference table")
        print("3. Add a custom wavenumber range")
        print("4. Exit")

        choice = input("Choose an option (1-
