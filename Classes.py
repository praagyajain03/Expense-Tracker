import json
import os

class Expense:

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
        if os.path.exists(self.filename):
            with open(self.filename) as file:
                self.expenses = json.load(file)

        else:
            self.expenses = []

    def save_expenses(self):
        with open(self.filename, "w") as file:
            json.dump(self.expenses, file, indent=4) 