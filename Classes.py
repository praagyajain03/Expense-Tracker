import json
import os

def file_method(val):
    if os.path.exists(r"C:\Users\My Pc\Documents\python\Expense Tracker Project\expenses.json"):
        with open(r"C:\Users\My Pc\Documents\python\Expense Tracker Project\expenses.json") as file:
            try:
                entries = json.load(file)
            except json.decoder.JSONDecodeError:
                return False
            else:
                if val == "id":
                    final_dict = entries[len(entries)-1]
                    id = final_dict["id"]
                    return id
                if val == "expenses":
                    return entries

    else:
        return False

class Expense:

    id = file_method("id")
    if not id:
        id = 0

    def __init__(self, description, amount, category, date):
        Expense.id += 1

        self.id = Expense.id
        self.description = description
        self.amount = amount
        self.category = category
        self.date = date

    def to_dict(self):
        return {"id" : self.id,
                "description" : self.description,
                "amount" : self.amount,
                "category" : self.category,
                "date" : self.date}


class ExpenseManager:
    def __init__(self, filename=r"C:\Users\My Pc\Documents\python\Expense Tracker Project\expenses.json"): 
        self.filename = filename
        self.expenses = []
        self.load_expenses()

    def add_expense(self, description, amount, category, date):
        expense = Expense(description, amount, category, date)
        self.expenses.append(expense.to_dict())
        self.save_expenses()

    def delete_expense(self, id):
        for expense in self.expenses:
            if expense["id"] == id:
                self.expenses.remove(expense)
                self.save_expenses()
                return True
        return False

    def search_expenses(self, description=None, date=None, id=None, category=None):
        temp = []

        if id:
            temp.append({"parameter" : "id"})
            for expense in self.expenses:
                if expense["id"] == id:
                    temp.append(expense)
                    return temp

        if description:
            temp.append({"parameter" : "description"})
            for expense in self.expenses:
                if description in expense["description"]:
                    temp.append(expense)
            return temp


        if category:
            temp.append({"parameter" : "catagory"})
            for expense in self.expenses:
                if expense["category"] == category:
                    temp.append(expense)
            return temp

        if date:
            temp.append({"parameter" : "date"})
            for expense in self.expenses:
                if expense["date"] == date:
                    temp.append(expense)
            return temp



    def load_expenses(self):
        expenses= file_method("expenses")
        if not expenses:
            self.expenses = []
        else:
            self.expenses = expenses

    def save_expenses(self):
        with open(self.filename, "w") as file:
            json.dump(self.expenses, file, indent=4) 