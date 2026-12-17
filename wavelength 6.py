
SPEED_OF_LIGHT_M_S = 2.99792458e8


def calculate_ir_properties(wavelength_um: float):
    """
    Given wavelength in micrometres (um), returns:
    - frequency in Hz (s^-1)
    - wavenumber in cm^-1
    """
    if wavelength_um <= 0:
        raise ValueError("Wavelength must be a positive number.")

    wavelength_m = wavelength_um * 1e-6
    wavelength_cm = wavelength_um * 1e-4

    frequency_hz = SPEED_OF_LIGHT_M_S / wavelength_m
    wavenumber_cm = 1.0 / wavelength_cm

    return frequency_hz, wavenumber_cm


def main():
    print("=== IR Spectroscopy: Wavelength to Frequency & Wavenumber ===")
    try:
        wavelength_um = float(input("Enter wavelength in micrometres (um): ").strip())
        freq_hz, wavenumber_cm = calculate_ir_properties(wavelength_um)

        print("\n--- Results ---")
        print(f"Wavelength (λ)   : {wavelength_um:.6g} um")
        print(f"Frequency (ν)    : {freq_hz:.6e} Hz (s⁻¹)")
        print(f"Wavenumber (ν̄)   : {wavenumber_cm:.4f} cm⁻¹")
    except ValueError as e:
        print(f"Invalid input: {e}")


if __name__ == "__main__":
    main()
