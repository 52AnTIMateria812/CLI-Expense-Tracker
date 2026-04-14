import uuid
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
    def __init__(self):
        self.expenses = []

    def add_expense(self, amount, category, description):
        expense = Expense(amount, category, description)
        self.expenses.append(expense)
        return expense

    def remove_expense(self, expense_id):
        self.expenses = [e for e in self.expenses if e.id != expense_id]

    def get_expenses(self, category=None):
        if category:
            return [e for e in self.expenses if e.category == category]
        return self.expenses

    def get_total(self, category=None):
        expenses = self.get_expenses(category)
        return sum(e.amount for e in expenses)
