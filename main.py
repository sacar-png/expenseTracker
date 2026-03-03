from expense_manager import add_expense, list_expenses, delete_expense
from report_generator import show_total, show_by_category
from utils import get_today

print("=== EXPENSE TRACKER v0.1 ===")

while True:
    print("\n1. Add expense")
    print("2. List expenses")
    print("3. Delete expense")
    print("4. Total spent")
    print("5. By category")
    print("6. Exit")
    choice = input("Pick: ")
    
    if choice == "1":
        try:
            amt = float(input("Amount: "))
            cat = input("Category: ")
            date = input("Date (yyyy-mm-dd) or press enter for today: ")
            if not date:
                date = get_today()
            add_expense(amt, cat, date)
            print("Added!")
        except:
            print("Bad input lol")
    
    elif choice == "2":
        list_expenses()
    
    elif choice == "3":
        list_expenses()
        try:
            idx = int(input("Index to delete: "))
            delete_expense(idx)
        except:
            print("Bad index")
    
    elif choice == "4":
        show_total()
    
    elif choice == "5":
        show_by_category()
    
    elif choice == "6":
        print("bye")
        break
    
    else:
        print("wrong number dummy")