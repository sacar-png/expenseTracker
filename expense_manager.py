from data_handler import load, save

def add_expense(amount, category, date):
    data = load()
    data.append({"amount": amount, "category": category, "date": date})
    save(data)

def list_expenses():
    data = load()
    if not data:
        print("nothing here")
        return
    for i, e in enumerate(data):
        print(f"{i}: {e['date']} | {e['category']} | ${e['amount']}")

def delete_expense(index):
    data = load()
    if 0 <= index < len(data):
        del data[index]
        save(data)
        print("deleted")
    else:
        print("no such index")