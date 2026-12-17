def calculate_total_hardness(sample_volume_ml: float, edta_volume_ml: float, edta_molarity: float) -> float:
    """Calculate total water hardness in ppm (mg/L) as CaCO3 from EDTA titration data."""
    if sample_volume_ml <= 0:
        raise ValueError("Water sample volume (S) must be greater than 0.")
    if edta_volume_ml < 0:
        raise ValueError("EDTA volume consumed (V) cannot be negative.")
    if edta_molarity <= 0:
        raise ValueError("EDTA molarity (M) must be greater than 0.")

    return (edta_volume_ml * edta_molarity * 100000) / sample_volume_ml


def classify_hardness(hardness_ppm: float) -> str:
    """Classify water hardness using standard USGS mg/L as CaCO3 thresholds."""
    if hardness_ppm <= 60:
        return "Soft"
    elif hardness_ppm <= 120:
        return "Moderately Hard"
    elif hardness_ppm <= 180:
        return "Hard"
    else:
        return "Very Hard"


def calculate_hardness_percentages(temporary_hardness: float, permanent_hardness: float) -> tuple[float, float, float]:
    """Return (total, temporary_percent, permanent_percent) given temporary and permanent hardness."""
    if temporary_hardness < 0 or permanent_hardness < 0:
        raise ValueError("Hardness values cannot be negative.")

    total = temporary_hardness + permanent_hardness
    if total == 0:
        raise ValueError("Total hardness must be greater than 0 to compute percentages.")

    temp_pct = (temporary_hardness / total) * 100
    perm_pct = (permanent_hardness / total) * 100
    return total, temp_pct, perm_pct


def get_positive_float(prompt: str, allow_zero: bool = False) -> float:
    """Prompt the user until a valid numeric value is entered."""
    while True:
        try:
            val = float(input(prompt))
            if allow_zero and val >= 0:
                return val
            if not allow_zero and val > 0:
                return val
            print("Please enter a valid number greater than zero." if not allow_zero else "Please enter a non-negative number.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def main() -> None:
    print("=== Water Quality Analysis: EDTA Hardness & Contribution Calculator ===\n")

    # Task 1: Total Hardness via EDTA Titration
    sample_vol = get_positive_float("Enter volume of water sample (S in mL): ")
    edta_vol = get_positive_float("Enter volume of EDTA consumed (V in mL): ", allow_zero=True)
    edta_mol = get_positive_float("Enter molarity of EDTA (M in mol/L): ")

    total_hardness = calculate_total_hardness(sample_vol, edta_vol, edta_mol)
    category = classify_hardness(total_hardness)

    print("\n--- Titration Results ---")
    print(f"Total Hardness : {total_hardness:.2f} mg/L (ppm) as CaCO3")
    print(f"Water Category : {category}")

    # Additional Task: Temporary vs. Permanent Hardness Percentage
    choice = input("\nDo you want to calculate temporary and permanent hardness percentages? (y/n): ").strip().lower()
    if choice in ("y", "yes"):
        temp_hardness = get_positive_float("Enter temporary (carbonate) hardness (mg/L as CaCO3): ", allow_zero=True)
        perm_hardness = get_positive_float("Enter permanent (non-carbonate) hardness (mg/L as CaCO3): ", allow_zero=True)

        try:
            combined_total, temp_pct, perm_pct = calculate_hardness_percentages(temp_hardness, perm_hardness)
            print("\n--- Hardness Contribution Breakdown ---")
            print(f"Combined Hardness  : {combined_total:.2f} mg/L as CaCO3")
            print(f"Temporary Hardness : {temp_hardness:.2f} mg/L ({temp_pct:.2f}%)")
            print(f"Permanent Hardness : {perm_hardness:.2f} mg/L ({perm_pct:.2f}%)")
        except ValueError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()
