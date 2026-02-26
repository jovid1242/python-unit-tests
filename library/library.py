from datetime import datetime, timedelta

class Book:
    def __init__(self, title, author, isbn):
        self.id = id(self)
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True

class Reader:
    def __init__(self, name, email):
        self.id = id(self)
        self.name = name
        self.email = email
        self.books = [] 

class Library:
    def __init__(self):
        self.books = {}
        self.readers = {}
        self.borrows = {} 
    
    def add_book(self, title, author, isbn):
        if any(b.isbn == isbn for b in self.books.values()):
            raise ValueError(f"Книга с ISBN {isbn} уже есть")
        book = Book(title, author, isbn)
        self.books[book.id] = book
        return book
    
    def get_book(self, book_id):
        return self.books.get(book_id)
    
    def get_all_books(self):
        return list(self.books.values())
    
    def delete_book(self, book_id):
        book = self.get_book(book_id)
        if book and book.available:
            del self.books[book_id]
            return True
        return False
    
    def add_reader(self, name, email):
        if any(r.email == email for r in self.readers.values()):
            raise ValueError(f"Читатель с email {email} уже есть")
        reader = Reader(name, email)
        self.readers[reader.id] = reader
        return reader
    
    def get_reader(self, reader_id):
        return self.readers.get(reader_id)
    
    def delete_reader(self, reader_id):
        reader = self.get_reader(reader_id)
        if reader and not reader.books:
            del self.readers[reader_id]
            return True
        return False
    
    def borrow_book(self, book_id, reader_id):
        book = self.get_book(book_id)
        reader = self.get_reader(reader_id)
        
        if not book or not reader:
            return False
        if not book.available:
            return False
        if len(reader.books) >= 3:
            return False
        
        book.available = False
        reader.books.append(book_id)
        self.borrows[book_id] = (reader_id, datetime.now())
        return True
    
    def return_book(self, book_id, reader_id):
        book = self.get_book(book_id)
        reader = self.get_reader(reader_id)
        
        if not book or not reader:
            return False
        if book_id not in reader.books:
            return False
        
        book.available = True
        reader.books.remove(book_id)
        del self.borrows[book_id]
        return True
    
    def get_reader_books(self, reader_id):
        reader = self.get_reader(reader_id)
        if not reader:
            return []
        return [self.get_book(bid) for bid in reader.books]
    
    def get_available_books(self):
        return [b for b in self.books.values() if b.available]