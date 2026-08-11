import Classes as C
from python import int_check
import re

Manager = C.ExpenseManager()
keep_going = True

while keep_going:
    print("Welcome To Expense Manager\n")
    print("Choose Which Action You would Like to Perform\n")
    print("1. Add Expense\n2. Search Expense\n3. Display Expenses\n4. Delete Expense")

    user_input = int_check("Choose what operation to perform: ", 1, 5)
    print()

    match user_input:
        case 1:
            description = input("Enter Description: ").strip()
            amount = int_check("Enter Amount: ")
            catagory = input("Enter Catagory: ").strip()

            while True:
                date = input("Enter Date (DD/MM/YYYY): ").strip()

                if re.fullmatch(r'^(0[1-9]|[12]\d|3[01])/(0[1-9]|1[0-2])/\d{4}$', date):
                    break
                else:
                    print("Please Enter Date in format DD/MM/YYYY")

            
            Manager.add_expense(description, amount, catagory, date)
            print(f"\nSuccessfully Added Expense: {description} with ID: {len(Manager.expenses)}\n")

        case 2:
            print("Select What to search expense with")
            print("1. ID\n2. Description \n3. Date\n4. Catagory")
            search_param = int_check("Enter your Choice: ", 1, 4)
            match search_param:
                case 1:
                    _ = int_check("Enter ID: ")
                    results = Manager.search_expenses(id=_)
                case 2:
                    _ = input("Enter Description: ").strip()
                    results = Manager.search_expenses(description=_)
                case 3:
                    _ = input("Enter Date: ").strip()
                    results = Manager.search_expenses(date=_)
                case 4:
                    _ = input("Enter Catagory: ").strip()
                    results = Manager.search_expenses(catagory=_)

            print()
            if results:
                for expense in results:
                    for key, value in expense.items():
                        print(f"{key.capitalize()} : {value}", end="\n\n")
            else:
                print("No Search Results")

    _ = input("Would you Like to Continue (Y/N)?: ").upper()
    if _ == "N":
        keep_going = False
        print()