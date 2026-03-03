from data_handler import load

def show_total():
    data = load()
    total = 0
    for e in data:
        total += e["amount"]
    print(f"TOTAL SPENT: ${total}")

def show_by_category():
    data = load()
    cats = {}
    for e in data:
        c = e["category"]
        if c in cats:
            cats[c] += e["amount"]
        else:
            cats[c] = e["amount"]
    for c, t in cats.items():
        print(f"{c}: ${t}")