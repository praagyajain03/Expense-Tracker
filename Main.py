import Classes as C
from python import int_check
from re import fullmatch

def search_results(feild, val):
    query = {feild : val}
    results = Manager.search_expenses(**query)

    print()
    print(results[0]["parameter"].upper())

    if len(results) == 1:
            print("No Search Results Found")

    else:
        for single_dict in results:
            dict_items = iter(single_dict.items())
            next(dict_items, None)
        for key, value in dict_items:
                print(f"{key.capitalize()} : {value}")
    print()


Manager = C.ExpenseManager()
keep_going = True

while keep_going:
    print("Welcome To Expense Manager\n")
    print("Choose Which Action You would Like to Perform\n")
    print("1. Add Expense\n2. Search Expense\n3. Display Expenses\n4. Delete Expense")

    user_input = int_check("Choose what operation to perform: ", 1, 4)
    print()

    match user_input:
        case 1:
            description = input("Enter Description: ").strip()
            amount = int_check("Enter Amount: ", 0)
            category = input("Enter Catagory: ").strip()

            while True:
                date = input("Enter Date (DD/MM/YYYY): ").strip()

                if fullmatch(r'^(0[1-9]|[12]\d|3[01])/(0[1-9]|1[0-2])/\d{4}$', date):
                    break
                else:
                    print("Please Enter Date in format DD/MM/YYYY")

            
            Manager.add_expense(description, amount, category, date)
            print(f"\nSuccessfully Added Expense: {description} with ID: {len(Manager.expenses)}\n")

        case 2:
            id_check = False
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
                search_results("id", id)
                id_check = True

            if not id_check:
                if search_description == 1:
                    description = input("Please Enter the Description: ").strip()
                    search_results("description", description)

                if search_catagory == 1:
                    category = input("Please Enter the Catagory: ").strip()
                    search_results("category", category)

                if search_date == 1:
                    date = input("Please Enter the Date: ").strip()
                    search_results("date", date)

                


    _ = input("Would you Like to Continue (Y/N)?: ").upper()
    if _ == "N":
        keep_going = False
        print()