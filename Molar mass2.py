MOLAR_MASS = {
    "Ca(HCO3)2": 162.0,
    "Mg(HCO3)2": 146.0,
    "CaSO4": 136.0,
    "CaCl2": 111.0,
    "MgSO4": 120.0,
    "MgCl2": 95.0,
    "CO2": 44.0,
}

LIME_FACTOR = 74.0 / 100.0
SODA_FACTOR = 106.0 / 100.0


def to_caco3_eq(conc, species):
    return conc * (100.0 / MOLAR_MASS[species])


def calculate_lime_soda(volume_liters, salts):
    ca_bicarb_eq = to_caco3_eq(salts["Ca(HCO3)2"], "Ca(HCO3)2")
    mg_bicarb_eq = to_caco3_eq(salts["Mg(HCO3)2"], "Mg(HCO3)2")
    ca_sulfate_eq = to_caco3_eq(salts["CaSO4"], "CaSO4")
    ca_chloride_eq = to_caco3_eq(salts["CaCl2"], "CaCl2")
    mg_sulfate_eq = to_caco3_eq(salts["MgSO4"], "MgSO4")
    mg_chloride_eq = to_caco3_eq(salts["MgCl2"], "MgCl2")
    co2_eq = to_caco3_eq(salts["CO2"], "CO2")

    lime_caco3_mg_l = ca_bicarb_eq + 2.0 * mg_bicarb_eq + mg_sulfate_eq + mg_chloride_eq + co2_eq
    soda_caco3_mg_l = ca_sulfate_eq + ca_chloride_eq + mg_sulfate_eq + mg_chloride_eq

    lime_mg_l = lime_caco3_mg_l * LIME_FACTOR
    soda_mg_l = soda_caco3_mg_l * SODA_FACTOR

    lime_g = (lime_mg_l * volume_liters) / 1000.0
    soda_g = (soda_mg_l * volume_liters) / 1000.0
    total_g = lime_g + soda_g

    return lime_g, soda_g, total_g


def get_float(prompt):
    while True:
        raw = input(prompt).strip()
        if raw == "":
            return 0.0
        try:
            val = float(raw)
            if val >= 0:
                return val
        except ValueError:
            pass
        print("Valid non-negative number daalo.")


def lime_soda_calculator():
    volume = get_float("Volume of water (in liters): ")
    if volume <= 0:
        print("Volume 0 se zyada hona chahiye.")
        return

    print("Concentrations mg/L mein daalo (0 ke liye Enter dabao):")
    salts = {
        "Ca(HCO3)2": get_float("  Ca(HCO3)2: "),
        "Mg(HCO3)2": get_float("  Mg(HCO3)2: "),
        "CaSO4": get_float("  CaSO4: "),
        "CaCl2": get_float("  CaCl2: "),
        "MgSO4": get_float("  MgSO4: "),
        "MgCl2": get_float("  MgCl2: "),
        "CO2": get_float("  CO2: "),
    }

    lime_g, soda_g, total_g = calculate_lime_soda(volume, salts)
    print(f"\nLime [Ca(OH)2] required : {lime_g:.2f} g ({lime_g/1000:.4f} kg)")
    print(f"Soda [Na2CO3] required : {soda_g:.2f} g ({soda_g/1000:.4f} kg)")
    print(f"Total chemical required: {total_g:.2f} g ({total_g/1000:.4f} kg)")


METHODS = {
    "1": {
        "name": "Lime-Soda Process",
        "principle": "Ca(OH)2 aur Na2CO3 mila kar hardness salts ko insoluble precipitates (CaCO3, Mg(OH)2) ke roop mein alag kiya jata hai.",
        "advantages": [
            "Bade volume ke paani ke liye economical hai.",
            "TDS aur alkalinity kam karta hai.",
            "Fe, Mn aur dissolved CO2 hatane mein madad karta hai.",
        ],
    },
    "2": {
        "name": "Zeolite Process",
        "principle": "Paani ko sodium zeolite (Na2Z) bed se guzara jata hai jahan Ca2+/Mg2+ ions exchange hokar Na+ ions lete hain. Regeneration NaCl brine se hota hai.",
        "advantages": [
            "Compact setup, simple operation aur koi sludge nahi banta.",
            "Bahut soft paani deta hai (~0-15 mg/L as CaCO3).",
            "Hardness mein badlav ko aasani se handle karta hai.",
        ],
    },
    "3": {
        "name": "Ion Exchange Process",
        "principle": "Paani pehle cation resin (H+ exchange) aur phir anion resin (OH- exchange) se guzarta hai; H+ aur OH- milkar H2O banate hain.",
        "advantages": [
            "High-pressure boilers ke liye lagbhag demineralized paani deta hai.",
            "Cations aur anions dono hatata hai.",
            "TDS ko kaafi had tak kam karta hai.",
        ],
    },
}


def show_method(key):
    m = METHODS[key]
    print(f"\n--- {m['name']} ---")
    print("Working Principle:", m["principle"])
    print("Major Advantages:")
    for adv in m["advantages"]:
        print(" -", adv)


def methods_menu():
    while True:
        print("\n1. Lime-Soda Process")
        print("2. Zeolite Process")
        print("3. Ion Exchange Process")
        print("4. Compare All Three")
        print("5. Back")
        ch = input("Choice (1-5): ").strip()
        if ch in ("1", "2", "3"):
            show_method(ch)
        elif ch == "4":
            for k in ("1", "2", "3"):
                show_method(k)
        elif ch == "5":
            break
        else:
            print("Galat choice.")


def main():
    while True:
        print("\n1. Lime-Soda Chemical Calculator")
        print("2. Softening Methods Comparison Menu")
        print("3. Exit")
        ch = input("Choice (1-3): ").strip()
        if ch == "1":
            lime_soda_calculator()
        elif ch == "2":
            methods_menu()
        elif ch == "3":
            break
        else:
            print("Galat choice.")


if __name__ == "__main__":
    main()
