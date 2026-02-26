import unittest
from library import Library

class TestLibrary(unittest.TestCase):
    def setUp(self):
        self.lib = Library()
        self.book = self.lib.add_book("1984", "Оруэлл", "123-456")
        self.reader = self.lib.add_reader("Иван", "ivan@mail.ru")
    
    def test_add_book(self):
        book = self.lib.add_book("Война и мир", "Толстой", "789-012")
        self.assertEqual(book.title, "Война и мир")
        self.assertEqual(book.author, "Толстой")
        self.assertEqual(book.isbn, "789-012")
        self.assertTrue(book.available)
        self.assertEqual(len(self.lib.get_all_books()), 2)
    
    def test_add_duplicate_book(self):
        with self.assertRaises(ValueError):
            self.lib.add_book("Дубль", "Автор", "123-456")
    
    def test_delete_book(self):
        self.assertTrue(self.lib.delete_book(self.book.id))
        self.assertEqual(len(self.lib.get_all_books()), 0)
        
        self.assertFalse(self.lib.delete_book(999))
    
    def test_delete_borrowed_book(self):
        self.lib.borrow_book(self.book.id, self.reader.id)
        self.assertFalse(self.lib.delete_book(self.book.id))
    
    def test_add_reader(self):
        reader = self.lib.add_reader("Петр", "petr@mail.ru")
        self.assertEqual(reader.name, "Петр")
        self.assertEqual(reader.email, "petr@mail.ru")
        self.assertEqual(len(self.lib.readers), 2)
    
    def test_delete_reader_with_books(self):
        self.lib.borrow_book(self.book.id, self.reader.id)
        self.assertFalse(self.lib.delete_reader(self.reader.id))
    
    def test_delete_reader_without_books(self):
        self.assertTrue(self.lib.delete_reader(self.reader.id))
    
    def test_borrow_book(self):
        result = self.lib.borrow_book(self.book.id, self.reader.id)
        self.assertTrue(result)
        self.assertFalse(self.book.available)
        self.assertIn(self.book.id, self.reader.books)
        self.assertIn(self.book.id, self.lib.borrows)
    
    def test_borrow_already_borrowed(self):
        self.lib.borrow_book(self.book.id, self.reader.id)
        result = self.lib.borrow_book(self.book.id, self.reader.id)
        self.assertFalse(result)
    
    def test_borrow_more_than_limit(self):
        book2 = self.lib.add_book("Книга 2", "Автор", "111")
        book3 = self.lib.add_book("Книга 3", "Автор", "222")
        book4 = self.lib.add_book("Книга 4", "Автор", "333")
        
        self.lib.borrow_book(self.book.id, self.reader.id)
        self.lib.borrow_book(book2.id, self.reader.id)
        self.lib.borrow_book(book3.id, self.reader.id)
        
        result = self.lib.borrow_book(book4.id, self.reader.id)
        self.assertFalse(result)
    
    def test_return_book(self):
        self.lib.borrow_book(self.book.id, self.reader.id)
        result = self.lib.return_book(self.book.id, self.reader.id)
        
        self.assertTrue(result)
        self.assertTrue(self.book.available)
        self.assertNotIn(self.book.id, self.reader.books)
        self.assertNotIn(self.book.id, self.lib.borrows)
    
    def test_return_not_borrowed(self):
        result = self.lib.return_book(self.book.id, self.reader.id)
        self.assertFalse(result)
    
    def test_get_available_books(self):
        self.lib.borrow_book(self.book.id, self.reader.id)
        available = self.lib.get_available_books()
        self.assertEqual(len(available), 0)

if __name__ == '__main__':
    unittest.main()