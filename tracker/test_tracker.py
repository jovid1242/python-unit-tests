import unittest
from tracker import ExpenseTracker

class TestExpense(unittest.TestCase):
    def setUp(self):
        self.tracker = ExpenseTracker()
    
    def test_add_income(self):
        trans = self.tracker.add_income(50000, "Зарплата", "За март")
        self.assertEqual(trans.amount, 50000)
        self.assertEqual(trans.category, "Зарплата")
        self.assertEqual(trans.type, 'income')
        self.assertEqual(len(self.tracker.get_all()), 1)
    
    def test_add_expense(self):
        trans = self.tracker.add_expense(1500, "Еда", "Обед")
        self.assertEqual(trans.amount, 1500)
        self.assertEqual(trans.category, "Еда")
        self.assertEqual(trans.type, 'expense')
        self.assertEqual(len(self.tracker.get_all()), 1)
    
    def test_add_negative_amount(self):
        with self.assertRaises(ValueError):
            self.tracker.add_income(-100, "Тест")
    
    def test_get_by_type(self):
        self.tracker.add_income(50000, "Зарплата")
        self.tracker.add_expense(1000, "Еда")
        self.tracker.add_expense(500, "Транспорт")
        
        income = self.tracker.get_by_type('income')
        expense = self.tracker.get_by_type('expense')
        
        self.assertEqual(len(income), 1)
        self.assertEqual(len(expense), 2)
    
    def test_delete(self):
        trans = self.tracker.add_income(1000, "Тест")
        self.assertEqual(len(self.tracker.get_all()), 1)
        
        self.tracker.delete(trans.id)
        self.assertEqual(len(self.tracker.get_all()), 0)
        
        self.assertFalse(self.tracker.delete(999))
    
    def test_total_income(self):
        self.tracker.add_income(50000, "Зарплата")
        self.tracker.add_income(10000, "Фриланс")
        self.tracker.add_expense(3000, "Еда")
        
        self.assertEqual(self.tracker.total_income(), 60000)
    
    def test_total_expense(self):
        self.tracker.add_expense(1000, "Еда")
        self.tracker.add_expense(500, "Транспорт")
        self.tracker.add_expense(2000, "Развлечения")
        self.tracker.add_income(50000, "Зарплата")
        
        self.assertEqual(self.tracker.total_expense(), 3500)
    
    def test_balance(self):
        self.tracker.add_income(50000, "Зарплата")
        self.tracker.add_income(10000, "Фриланс")
        self.tracker.add_expense(3000, "Еда")
        self.tracker.add_expense(2000, "Транспорт")
        
        self.assertEqual(self.tracker.balance(), 55000) 
    
    def test_by_category(self):
        self.tracker.add_income(50000, "Зарплата")
        self.tracker.add_income(10000, "Фриланс")
        self.tracker.add_expense(3000, "Еда")
        self.tracker.add_expense(2000, "Еда")
        self.tracker.add_expense(1000, "Транспорт")
        
        all_cats = self.tracker.by_category()
        self.assertEqual(all_cats["Зарплата"], 50000)
        self.assertEqual(all_cats["Фриланс"], 10000)
        self.assertEqual(all_cats["Еда"], 5000)
        self.assertEqual(all_cats["Транспорт"], 1000)
        
        expense_cats = self.tracker.by_category('expense')
        self.assertEqual(expense_cats["Еда"], 5000)
        self.assertEqual(expense_cats["Транспорт"], 1000)
        self.assertNotIn("Зарплата", expense_cats)
    
    def test_top_categories(self):
        self.tracker.add_expense(5000, "Еда")
        self.tracker.add_expense(3000, "Еда")
        self.tracker.add_expense(2000, "Транспорт")
        self.tracker.add_expense(4000, "Развлечения")
        self.tracker.add_expense(1000, "Одежда")
        
        top = self.tracker.top_categories('expense', 3)
        
        self.assertEqual(len(top), 3)
        self.assertEqual(top[0][0], "Еда")     
        self.assertEqual(top[1][0], "Развлечения") 
        self.assertEqual(top[2][0], "Транспорт")   
    
    def test_monthly_summary(self):
        from datetime import date
        
        import types
        t1 = self.tracker.add_income(50000, "Зарплата")
        t1.date = date(2024, 3, 10)
        
        t2 = self.tracker.add_expense(3000, "Еда")
        t2.date = date(2024, 3, 15)
        
        t3 = self.tracker.add_expense(2000, "Транспорт")
        t3.date = date(2024, 4, 5)
        
        summary = self.tracker.monthly_summary(2024, 3)
        self.assertEqual(summary['income'], 50000)
        self.assertEqual(summary['expense'], 3000)
        self.assertEqual(summary['balance'], 47000)
    
    def test_complete_scenario(self):
        
        self.tracker.add_income(100000, "Зарплата", "Март")
        self.tracker.add_income(20000, "Фриланс", "Проект")
        
        self.tracker.add_expense(15000, "Продукты", "Ашан")
        self.tracker.add_expense(5000, "Рестораны", "Кафе")
        self.tracker.add_expense(3000, "Транспорт", "Такси")
        
        self.assertEqual(self.tracker.balance(), 97000) 
        
        expense_cats = self.tracker.by_category('expense')
        self.assertEqual(expense_cats["Продукты"], 15000)
        
        top = self.tracker.top_categories('expense')
        self.assertEqual(top[0][0], "Продукты")
        
        trans = self.tracker.get_by_type('expense')[0]
        self.tracker.delete(trans.id)
        
        self.assertEqual(self.tracker.balance(), 112000) 

if __name__ == '__main__':
    unittest.main()