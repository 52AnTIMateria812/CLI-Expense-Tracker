import uuid
import json
import os
from datetime import datetime

class Expense:
    def __init__(self, amount, category, description, date=None, id=None):
        self.id = id if id else str(uuid.uuid4())
        self.amount = float(amount)
        self.category = category
        self.description = description
        self.date = date if date else datetime.now().isoformat()

    def to_dict(self):
        return {
            'id': self.id,
            'amount': self.amount,
            'category': self.category,
            'description': self.description,
            'date': self.date
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            amount=data['amount'],
            category=data['category'],
            description=data['description'],
            date=data['date'],
            id=data.get('id')
        )

class ExpenseManager:
    def __init__(self, storage_file='data.json'):
        self.storage_file = storage_file
        self.expenses = []
        self.load_expenses()

    def add_expense(self, amount, category, description):
        expense = Expense(amount, category, description)
        self.expenses.append(expense)
        self.save_expenses()
        return expense

    def remove_expense(self, expense_id):
        self.expenses = [e for e in self.expenses if e.id != expense_id]
        self.save_expenses()

    def get_expenses(self, category=None):
        if category:
            return [e for e in self.expenses if e.category == category]
        return self.expenses

    def get_total(self, category=None):
        expenses = self.get_expenses(category)
        return sum(e.amount for e in expenses)

    def save_expenses(self):
        with open(self.storage_file, 'w', encoding='utf-8') as f:
            json.dump([e.to_dict() for e in self.expenses], f, ensure_ascii=False, indent=4)

    def load_expenses(self):
        if not os.path.exists(self.storage_file):
            self.expenses = []
            return
        try:
            with open(self.storage_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.expenses = [Expense.from_dict(d) for d in data]
        except (json.JSONDecodeError, KeyError):
            self.expenses = []
