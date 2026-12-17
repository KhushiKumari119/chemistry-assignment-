

POLYMERS = {
    "pvc": {
        "name": "PVC (Polyvinyl Chloride)",
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": ["Vinyl chloride"],
        "properties": "Rigid or flexible depending on plasticizers, chemically resistant, flame-retardant, good electrical insulator.",
        "applications": "Pipes and fittings, cable insulation, window frames, vinyl flooring.",
    },
    "pmma": {
        "name": "PMMA (Polymethyl Methacrylate)",
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": ["Methyl methacrylate"],
        "properties": "Optically clear (high light transmission), lightweight, weather-resistant, rigid.",
        "applications": "Aircraft canopies, optical lenses, illuminated signs, aquariums, glazing.",
    },
    "teflon": {
        "name": "Teflon (PTFE - Polytetrafluoroethylene)",
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": ["Tetrafluoroethylene"],
        "properties": "Very low friction, extreme chemical and thermal resistance, non-stick surface.",
        "applications": "Non-stick cookware coatings, chemical-resistant seals/gaskets, bearings, high-temp insulation.",
    },
    "nylon-6": {
        "name": "Nylon-6",
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": ["Caprolactam"],
        "properties": "High tensile strength, tough, good abrasion resistance, self-lubricating.",
        "applications": "Gears, ropes, tire cords, filaments, industrial textiles.",
    },
    "nylon-6,6": {
        "name": "Nylon-6,6",
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": ["Hexamethylenediamine", "Adipic acid"],
        "properties": "High mechanical strength, stiffness, thermal stability, good wear resistance.",
        "applications": "Automotive engine parts, gears, bearings, brush bristles, structural components.",
    },
    "polyester": {
        "name": "Polyester (PET)",
        "type": "Thermoplastic",
        "biodegradable": False,
        "monomers": ["Ethylene glycol", "Terephthalic acid (or dimethyl terephthalate)"],
        "properties": "High strength-to-weight ratio, low moisture absorption, crease-resistant, good dimensional stability.",
        "applications": "Beverage bottles, textile fibers, films/tapes, packaging.",
    },
    "phenol-formaldehyde resin": {
        "name": "Phenol-Formaldehyde Resin (Bakelite)",
        "type": "Thermosetting",
        "biodegradable": False,
        "monomers": ["Phenol", "Formaldehyde"],
        "properties": "Hard, rigid, heat-resistant, good electrical insulator, does not soften on heating.",
        "applications": "Electrical switches/plugs, appliance handles, circuit boards, molded components.",
    },
    "urea-formaldehyde resin": {
        "name": "Urea-Formaldehyde Resin",
        "type": "Thermosetting",
        "biodegradable": False,
        "monomers": ["Urea", "Formaldehyde"],
        "properties": "Hard surface, good adhesive strength, light/clear base color (can be brightly pigmented), heat-set.",
        "applications": "Particleboard/plywood adhesives, laminates, buttons, molded electrical parts.",
    },
    "buna-n": {
        "name": "Buna-N (Nitrile Rubber)",
        "type": "Thermosetting (Elastomer / Vulcanized)",
        "biodegradable": False,
        "monomers": ["1,3-Butadiene", "Acrylonitrile"],
        "properties": "Excellent oil, fuel, and solvent resistance, good abrasion resistance, flexible.",
        "applications": "Fuel hoses, oil seals, O-rings, chemical/protective gloves.",
    },
    "buna-s": {
        "name": "Buna-S (Styrene-Butadiene Rubber / SBR)",
        "type": "Thermosetting (Elastomer / Vulcanized)",
        "biodegradable": False,
        "monomers": ["1,3-Butadiene", "Styrene"],
        "properties": "Good abrasion resistance, high grip/traction, cost-effective elasticity when vulcanized.",
        "applications": "Automobile tires, shoe soles, conveyor belts, rubberized floor mats.",
    },
    # Biodegradable polymers (separate category)
    "pla": {
        "name": "PLA (Polylactic Acid)",
        "type": "Thermoplastic",
        "biodegradable": True,
        "monomers": ["Lactic acid (or lactide)"],
        "properties": "Biodegradable under industrial composting, derived from renewable resources, rigid, moderate strength.",
        "applications": "Food packaging, disposable cutlery, 3D printing filaments, medical sutures/scaffolds.",
    },
    "pha": {
        "name": "PHA (Polyhydroxyalkanoates)",
        "type": "Thermoplastic",
        "biodegradable": True,
        "monomers": ["Hydroxyalkanoic acids (e.g., 3-hydroxybutyrate)"],
        "properties": "Biodegradable in soil and marine environments, biocompatible, tunable flexibility.",
        "applications": "Eco-friendly packaging, agricultural films, biomedical implants and drug delivery.",
    },
    "pcl": {
        "name": "PCL (Polycaprolactone)",
        "type": "Thermoplastic",
        "biodegradable": True,
        "monomers": ["epsilon-Caprolactone"],
        "properties": "Biodegradable, low melting point, flexible, good compatibility with other polymers.",
        "applications": "Controlled-release drug delivery, tissue engineering scaffolds, specialty biodegradable blends.",
    },
}

ALIASES = {
    "ptfe": "teflon",
    "polytetrafluoroethylene": "teflon",
    "polyvinyl chloride": "pvc",
    "polymethyl methacrylate": "pmma",
    "nylon 6": "nylon-6",
    "nylon6": "nylon-6",
    "nylon 6,6": "nylon-6,6",
    "nylon6,6": "nylon-6,6",
    "pet": "polyester",
    "bakelite": "phenol-formaldehyde resin",
    "phenol formaldehyde": "phenol-formaldehyde resin",
    "pf resin": "phenol-formaldehyde resin",
    "urea formaldehyde": "urea-formaldehyde resin",
    "uf resin": "urea-formaldehyde resin",
    "nitrile rubber": "buna-n",
    "buna n": "buna-n",
    "sbr": "buna-s",
    "styrene butadiene": "buna-s",
    "buna s": "buna-s",
    "polylactic acid": "pla",
    "polyhydroxyalkanoates": "pha",
    "polycaprolactone": "pcl",
}


def normalize_key(user_input: str) -> str:
    cleaned = " ".join(user_input.strip().lower().split())
    return ALIASES.get(cleaned, cleaned)


def display_polymer(key: str) -> None:
    p = POLYMERS[key]
    print("\n" + "=" * 55)
    print(f"Polymer Name         : {p['name']}")
    print(f"Thermal Class        : {p['type']}")
    print(f"Biodegradable        : {'Yes (Biodegradable Polymer)' if p['biodegradable'] else 'No (Conventional / Non-biodegradable)'}")
    print(f"Monomer(s)           : {', '.join(p['monomers'])}")
    print(f"Important Properties : {p['properties']}")
    print(f"Engineering Uses     : {p['applications']}")
    print("=" * 55)


def list_polymers(only_biodegradable: bool = False) -> None:
    title = "Biodegradable Polymers" if only_biodegradable else "All Available Polymers"
    print(f"\n--- {title} ---")
    found = False
    for p in POLYMERS.values():
        if not only_biodegradable or p["biodegradable"]:
            tag = " [Biodegradable]" if p["biodegradable"] else ""
            print(f"- {p['name']} ({p['type']}){tag}")
            found = True
    if not found:
        print("No polymers found.")


def main() -> None:
    while True:
        print("\n=== Polymer Identification System ===")
        print("1. Identify a polymer by name")
        print("2. List all supported polymers")
        print("3. List biodegradable polymers separately")
        print("4. Exit")
        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            name = input("Enter polymer name (e.g., PVC, Nylon-6,6, Buna-N, PLA): ")
            key = normalize_key(name)
            if key in POLYMERS:
                display_polymer(key)
            else:
                print("\nPolymer not found. Try option 2 to see supported names.")
        elif choice == "2":
            list_polymers(only_biodegradable=False)
        elif choice == "3":
            list_polymers(only_biodegradable=True)
        elif choice == "4":
            print("Exiting Polymer Identification System.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
