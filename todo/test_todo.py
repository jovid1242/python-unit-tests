import unittest
from todo import TodoList

class TestTodo(unittest.TestCase):
    def setUp(self):
        self.todo = TodoList()
    
    def test_add_task(self):
        task = self.todo.add("Купить молоко", "В магазине у дома")
        self.assertEqual(task.title, "Купить молоко")
        self.assertEqual(task.description, "В магазине у дома")
        self.assertFalse(task.completed)
        self.assertEqual(len(self.todo.get_all()), 1)
    
    def test_get_task(self):
        task = self.todo.add("Тест")
        found = self.todo.get(task.id)
        self.assertEqual(found.id, task.id)
        self.assertIsNone(self.todo.get(999))
    
    def test_update_task(self):
        task = self.todo.add("Старое название")
        self.todo.update(task.id, title="Новое название", description="Новое описание")
        self.assertEqual(task.title, "Новое название")
        self.assertEqual(task.description, "Новое описание")
        
        self.todo.update(task.id, title="Только название")
        self.assertEqual(task.title, "Только название")
        self.assertEqual(task.description, "Новое описание")
    
    def test_delete_task(self):
        task = self.todo.add("Удалить меня")
        self.assertEqual(len(self.todo.get_all()), 1)
        
        self.todo.delete(task.id)
        self.assertEqual(len(self.todo.get_all()), 0)
        self.assertIsNone(self.todo.get(task.id))
    
    def test_complete_task(self):
        task = self.todo.add("Сделать тесты")
        self.assertFalse(task.completed)
        
        self.todo.complete(task.id)
        self.assertTrue(task.completed)
        
        self.todo.uncomplete(task.id)
        self.assertFalse(task.completed)
    
    def test_get_completed_and_pending(self):
        task1 = self.todo.add("Задача 1")
        task2 = self.todo.add("Задача 2")
        task3 = self.todo.add("Задача 3")
        
        self.todo.complete(task1.id)
        self.todo.complete(task2.id)
        
        self.assertEqual(len(self.todo.get_completed()), 2)
        self.assertEqual(len(self.todo.get_pending()), 1)

if __name__ == '__main__':
    unittest.main()