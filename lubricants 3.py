# Simple Lubricant Property Calculator

def get_lh(kv100):
    
    table = [
        (2, 7.99, 6.65),
        (4, 21.90, 16.32),
        (6, 42.00, 28.60),
        (8, 68.40, 43.10),
        (10, 101.20, 59.80),
        (15, 208.00, 110.50),
        (20, 345.00, 172.00),
    ]
    for i in range(len(table) - 1):
        y1, l1, h1 = table[i]
        y2, l2, h2 = table[i + 1]
        if y1 <= kv100 <= y2:
            t = (kv100 - y1) / (y2 - y1)
            return l1 + t * (l2 - l1), h1 + t * (h2 - h1)
    return table[-1][1], table[-1][2]

def calc_vi(kv40, kv100):
    L, H = get_lh(kv100)
    if kv40 >= H:
        return ((L - kv40) / (L - H)) * 100
    n = (len(str(int(H))) and __import__("math").log10(H / kv40)) / __import__("math").log10(kv100)
    return ((10 ** n - 1) / 0.00715) + 100

def get_oil(name):
    print(f"\n--- {name} ---")
    kv40 = float(input("Viscosity at 40°C: "))
    kv100 = float(input("Viscosity at 100°C: "))
    ratio = kv40 / kv100
    vi = calc_vi(kv40, kv100)

    flash = float(input("Flash point (°C): "))
    fire = float(input("Fire point (°C): "))
    fire_higher = fire > flash

    cloud = float(input("Cloud point (°C): "))
    pour = float(input("Pour point (°C): "))

    print(f"\nResults for {name}:")
    print(f"Viscosity Ratio: {ratio:.2f}")
    print(f"Viscosity Index (VI): {vi:.2f}")
    print(f"Fire point higher than flash point? {fire_higher}")
    print(f"Cloud Point: {cloud}°C | Pour Point: {pour}°C")
    return vi

vi1 = get_oil("Lubricant 1")
vi2 = get_oil("Lubricant 2")

print("\n--- Comparison ---")
if vi1 > vi2:
    print("Lubricant 1 has a higher Viscosity Index.")
elif vi2 > vi1:
    print("Lubricant 2 has a higher Viscosity Index.")
else:
    print("Both lubricants have the same Viscosity Index.")
