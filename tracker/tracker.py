from datetime import datetime, date

class Transaction:
    def __init__(self, amount, category, description, trans_type):
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        
        self.id = id(self)
        self.amount = amount
        self.category = category
        self.description = description
        self.type = trans_type  
        self.date = date.today()

class ExpenseTracker:
    def __init__(self):
        self.transactions = []
    
    def add_income(self, amount, category, description=""):
        trans = Transaction(amount, category, description, 'income')
        self.transactions.append(trans)
        return trans
    
    def add_expense(self, amount, category, description=""):
        trans = Transaction(amount, category, description, 'expense')
        self.transactions.append(trans)
        return trans
    
    def get_all(self):
        return self.transactions
    
    def get_by_type(self, trans_type):
        return [t for t in self.transactions if t.type == trans_type]
    
    def delete(self, trans_id):
        for i, t in enumerate(self.transactions):
            if t.id == trans_id:
                del self.transactions[i]
                return True
        return False
    
    def total_income(self):
        return sum(t.amount for t in self.transactions if t.type == 'income')
    
    def total_expense(self):
        return sum(t.amount for t in self.transactions if t.type == 'expense')
    
    def balance(self):
        return self.total_income() - self.total_expense()
    
    def by_category(self, trans_type=None):
        result = {}
        
        for t in self.transactions:
            if trans_type and t.type != trans_type:
                continue
            if t.category not in result:
                result[t.category] = 0
            result[t.category] += t.amount
        
        return result
    
    def top_categories(self, trans_type, n=3):
        cats = self.by_category(trans_type)
        sorted_cats = sorted(cats.items(), key=lambda x: x[1], reverse=True)
        return sorted_cats[:n]
    
    def monthly_summary(self, year, month):
        income = 0
        expense = 0
        
        for t in self.transactions:
            if t.date.year == year and t.date.month == month:
                if t.type == 'income':
                    income += t.amount
                else:
                    expense += t.amount
        
        return {
            'income': income,
            'expense': expense,
            'balance': income - expense
        }
    
    def clear(self):
        self.transactions.clear()