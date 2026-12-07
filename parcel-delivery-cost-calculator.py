# Day 62 - 2026-12-07 - Parcel Delivery Cost Calculator
# Parcel pathanor khoroch ber kore: courier, ojon, Dhaka-r vitore/bahire, ar COD charge.
# Bangladesh er courier e parcel pathale koto lagbe, ar kon courier e sobcheye kom -
# age theke jante kaje lagbe, bishesh kore online e jinish bechle.
# NOTE: rate gulo anumanik (2026 er ashe-pasher sadharon rate); ashol rate courier
# er website/app e dekhe nile bhalo. --rate diye nijer rate o bosano jay.

import math
import sys

# Courier: (vitore base 1kg porjonto, vitore proti extra kg,
#           bahire base 1kg porjonto, bahire proti extra kg, COD %)
# Base mane prothom 1 kg porjonto charge; tarpor proti kg (vanga kg ke purno kg dhore) extra.
COURIERS = {
    "pathao": {
        "name": "Pathao Courier",
        "inside_base": 60, "inside_extra": 20,
        "outside_base": 120, "outside_extra": 30,
        "cod_percent": 1.0,
    },
    "redx": {
        "name": "RedX",
        "inside_base": 70, "inside_extra": 25,
        "outside_base": 130, "outside_extra": 35,
        "cod_percent": 1.0,
    },
    "sundarban": {
        "name": "Sundarban Courier",
        "inside_base": 50, "inside_extra": 15,
        "outside_base": 100, "outside_extra": 25,
        "cod_percent": 0.0,
    },
    "sa-paribahan": {
        "name": "SA Paribahan",
        "inside_base": 60, "inside_extra": 20,
        "outside_base": 110, "outside_extra": 30,
        "cod_percent": 0.0,
    },
    "paperfly": {
        "name": "Paperfly",
        "inside_base": 65, "inside_extra": 20,
        "outside_base": 120, "outside_extra": 30,
        "cod_percent": 1.0,
    },
}


def delivery_cost(courier_key, weight_kg, inside_dhaka=True, cod_amount=0):
    """Ekta courier e parcel pathanor mot khoroch ber kore.

    courier_key: COURIERS er key (jemon 'pathao')
    weight_kg: parcel er ojon (kg)
    inside_dhaka: True hole Dhaka-r vitore, False hole Dhaka-r bahire
    cod_amount: Cash on Delivery te kretar kach theke koto taka neya hobe (0 mane COD nai)
    """
    if courier_key not in COURIERS:
        raise ValueError("Ochena courier: " + courier_key)
    if weight_kg <= 0:
        raise ValueError("Ojon 0 er beshi hote hobe.")
    if cod_amount < 0:
        raise ValueError("COD amount 0 ba tar beshi hote hobe.")

    c = COURIERS[courier_key]
    if inside_dhaka:
        base = c["inside_base"]
        extra_rate = c["inside_extra"]
    else:
        base = c["outside_base"]
        extra_rate = c["outside_extra"]

    extra_kg = max(0, math.ceil(weight_kg) - 1)
    delivery_charge = base + extra_kg * extra_rate
    cod_charge = round(cod_amount * c["cod_percent"] / 100, 2) if cod_amount > 0 else 0
    total = delivery_charge + cod_charge
    return {
        "courier": c["name"],
        "weight_kg": weight_kg,
        "inside_dhaka": inside_dhaka,
        "delivery_charge": delivery_charge,
        "cod_charge": cod_charge,
        "total": total,
    }


def compare_all(weight_kg, inside_dhaka=True, cod_amount=0):
    """Sob courier er khoroch tulona kore, sobcheye kom ta age sajiye dey."""
    results = [delivery_cost(key, weight_kg, inside_dhaka, cod_amount)
               for key in COURIERS]
    results.sort(key=lambda r: r["total"])
    return results


def cheapest(weight_kg, inside_dhaka=True, cod_amount=0):
    """Sobcheye kom khoroch er courier ta dey."""
    return compare_all(weight_kg, inside_dhaka, cod_amount)[0]


def show(result):
    place = "Dhaka-r vitore" if result["inside_dhaka"] else "Dhaka-r bahire"
    print(f"{result['courier']}: {result['weight_kg']} kg, {place} — "
          f"delivery {result['delivery_charge']} tk + COD {result['cod_charge']} tk "
          f"= mot {result['total']} tk")


def run_tests():
    checks = [
        ("Pathao vitore 0.5kg, COD nai", delivery_cost("pathao", 0.5, True, 0)["total"], 60),
        ("Pathao vitore 2kg, COD nai", delivery_cost("pathao", 2, True, 0)["total"], 80),
        ("RedX bahire 1kg, COD 1000 tk", delivery_cost("redx", 1, False, 1000)["total"], 140),
        ("Sundarban bahire 3kg, COD nai", delivery_cost("sundarban", 3, False, 0)["total"], 150),
        ("SA Paribahan vitore 2.3kg (3kg dhore)", delivery_cost("sa-paribahan", 2.3, True, 0)["total"], 100),
        ("Sobcheye kom: 1kg vitore", cheapest(1, True, 0)["courier"], "Sundarban Courier"),
        ("Paperfly vitore 1kg, COD 2000 tk", delivery_cost("paperfly", 1, True, 2000)["total"], 85),
    ]
    for name, got, want in checks:
        status = "OK" if got == want else "BHUL"
        print(f"[{status}] {name}: pelam {got}, chai {want}")
        assert got == want, f"{name} fail: {got} != {want}"
    print("✅ Sob test pass: 7 ta hisab milche.")


def main():
    args = sys.argv[1:]
    if "--test" in args:
        run_tests()
        return

    if "--compare" in args:
        weight = float(args[args.index("--weight") + 1]) if "--weight" in args else 1
        inside = "--outside" not in args
        cod = float(args[args.index("--cod") + 1]) if "--cod" in args else 0
        print("Sob courier er tulona:")
        for r in compare_all(weight, inside, cod):
            show(r)
        best = cheapest(weight, inside, cod)
        print(f"Sobcheye kom: {best['courier']} — {best['total']} tk")
        return

    if "--weight" in args:
        weight = float(args[args.index("--weight") + 1])
        courier = "pathao"
        if "--courier" in args:
            courier = args[args.index("--courier") + 1]
        inside = "--outside" not in args
        cod = float(args[args.index("--cod") + 1]) if "--cod" in args else 0
        show(delivery_cost(courier, weight, inside, cod))
        return

    print("Parcel Delivery Cost Calculator")
    print("Courier:", ", ".join(COURIERS))
    weight = float(input("Parcel er ojon (kg): "))
    courier = input("Courier er nam [pathao]: ").strip().lower() or "pathao"
    place = input("Dhaka-r vitore (v) na bahire (b)? [v]: ").strip().lower()
    inside = place != "b"
    cod_text = input("COD amount (tk, na thakle 0): ").strip() or "0"
    cod = float(cod_text)
    print()
    show(delivery_cost(courier, weight, inside, cod))
    best = cheapest(weight, inside, cod)
    if best["courier"] != COURIERS[courier]["name"]:
        print(f"Sobcheye kom hobe {best['courier']} e — {best['total']} tk")


if __name__ == "__main__":
    main()
