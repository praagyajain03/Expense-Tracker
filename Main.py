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
            amount = int_check("Enter Amount: ", 0)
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
            print("Please choose what to Search Expenses with \n")

            print("ID?")
            search_id = int_check("1. Yes\n2. No\nChoose: ", 1, 2)
            if search_id == 2:
                print("Description?")
                search_description = int_check("1. Yes\n2. No\nChoose: ", 1, 2)

                print("Catagory?")
                search_catagory = int_check("1. Yes\n2. No\nChoose: ", 1, 2)

                print("Date")
                search_date = int_check("1. Yes\n2. No\nChoose: ", 1, 2)

            if search_id == 1:
                id = int_check("Please enter ID: ", 1)
                print()
                results = Manager.search_expenses(id=id)
                if results:
                    for key, value in results[0].items():
                        print(f"{key.capitalize()} : {value}")
                else:
                    print("No Search Results Found")
                print()
                


    _ = input("Would you Like to Continue (Y/N)?: ").upper()
    if _ == "N":
        keep_going = False
        print()