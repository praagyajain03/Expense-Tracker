import json
import os

class Expense:

    id = 0

    def __init__(self, description, amount, catagory, date):
        Expense.id += 1

        self.id = Expense.id
        self.description = description
        self.amount = amount
        self.catagory = catagory
        self.date = date

    def to_dict(self):
        return {"id" : self.id,
                "description" : self.description,
                "amount" : self.amount,
                "catagory" : self.catagory,
                "date" : self.date}


class ExpenseManager:
    def __init__(self, filename="expenses.txt"): 
        self.filename = filename
        self.expenses = []
        self.load_expenses()

    def add_expense(self, description, amount, catagory, date):
        expense = Expense(description, amount, catagory, date)
        self.expenses.append(expense.to_dict())

    def delete_expense(self, id):
        for expense in self.expenses:
            if expense["id"] == id:
                self.expenses.remove(expense)
                return True
            else:
                return False

    def search_expenses(self, description=None, date=None, id=None, catagory=None):
        temp = []
        for expense in self.expenses:
            if date is not None:
                if expense["date"] == date:
                    temp.append(expense)

            if id is not None:
                if expense["id"] == id:
                    temp.append(expense)
                    return temp

            if catagory is not None:
                if expense["catagory"] == catagory:
                    temp.append(expense)

            if description is not None:
                if expense["description"] == description:
                    temp.append(expense)

        return temp

    def load_expenses(self):
        pass