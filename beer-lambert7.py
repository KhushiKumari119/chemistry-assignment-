def calculate_concentration(absorbance: float, molar_absorptivity: float, path_length: float) -> float:
    """
    Calculates concentration (c) using the Beer-Lambert Law: A = eps * c * l => c = A / (eps * l).

    Parameters:
        absorbance (float): Measured absorbance (A)
        molar_absorptivity (float): Molar absorptivity (epsilon) in L/(mol*cm)
        path_length (float): Optical path length (l) in cm

    Returns:
        float: Concentration (c) in mol/L (M)
    """
    if molar_absorptivity <= 0:
        raise ValueError("Molar absorptivity (ε) must be greater than zero.")
    if path_length <= 0:
        raise ValueError("Path length (l) must be greater than zero.")
    if absorbance < 0:
        raise ValueError("Absorbance (A) cannot be negative.")

    return absorbance / (molar_absorptivity * path_length)


def main():
    print("=== UV Spectroscopy: Beer-Lambert Law Concentration Calculator ===")
    try:
        absorbance = float(input("Enter absorbance (A): ").strip())
        molar_absorptivity = float(input("Enter molar absorptivity (ε) [e.g., in L/(mol·cm)]: ").strip())
        path_length = float(input("Enter path length (l) [e.g., in cm]: ").strip())

        concentration = calculate_concentration(absorbance, molar_absorptivity, path_length)

        print("\n--- Results ---")
        print(f"Absorbance (A)           : {absorbance:.4f}")
        print(f"Molar Absorptivity (ε)   : {molar_absorptivity:.4e} L/(mol·cm)")
        print(f"Path Length (l)          : {path_length:.4f} cm")
        print(f"Concentration (c)        : {concentration:.6e} mol/L (M)")
        print(f"Concentration (in mM)    : {concentration * 1e3:.6g} mM")
        print(f"Concentration (in μM)    : {concentration * 1e6:.6g} μM")
    except ValueError as e:
        print(f"Invalid input: {e}")


if __name__ == "__main__":
    main()
