import json
import os

class Expense:

    id = 0

    def __init__(self, description, amount, catagory, date):
        self.description = description
        self.amount = amount
        self.catagory = catagory
        self.date = date
        Expense.id += 1

    def to_dict(self):
        return {"description" : self.description,
                "amount" : self.amount,
                "catagory" : self.catagory,
                "date" : self.date}

class ExpenseManager:
    def __init__(self, filename="expenses.txt"): 
        self.filename = filename
        self.expenses = []
        self.load_expenses()

    def add_expenses(self, description, amount, catagory, date):
        expense = Expense(description, amount, catagory, date)
        self.expenses.append(expense.to_dict())