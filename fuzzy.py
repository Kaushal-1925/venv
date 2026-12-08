
def membership(x, a, b, c):
    if x <= a or x >= c:
        return 0
    elif x == b:
        return 1
    elif x < b:
        return (x - a) / (b - a)
    else:
        return (c - x) / (c - b)


dirt = float(input("Enter dirt level (0-100): "))
quantity = float(input("Enter clothes quantity (0-10 kg): "))

if dirt < 0 or dirt > 100 or quantity < 0 or quantity > 10:
    print("Invalid input!")

else:
    # Fuzzification: Dirt level
    dl = max(0, (50 - dirt) / 50)
    dm = membership(dirt, 25, 50, 75)
    dh = max(0, (dirt - 50) / 50)

    # Fuzzification: Clothes quantity
    qs = max(0, (5 - quantity) / 5)
    qm = membership(quantity, 2, 5, 8)
    ql = max(0, (quantity - 5) / 5)

    # Fuzzy rules
    short = max(min(dl, qs), min(dl, qm))
    medium = max(min(dl, ql), min(dm, qs), min(dm, qm))
    long = max(min(dm, ql), min(dh, qs), min(dh, qm), min(dh, ql))

    # Defuzzification using weighted average
    time = (short * 20 + medium * 60 + long * 100) / (short + medium + long)

    print("Washing Time:", round(time, 2), "minutes")
