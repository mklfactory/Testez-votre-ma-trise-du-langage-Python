class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year


class Library:
    def __init__(self):
        self.books = []
        self.borrow_books = []  
        
    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, book_title):
        for book in self.books[:]:
            if book.title == book_title:
                self.books.remove(book)
                return
        for book in self.borrow_books[:]:
            if book.title == book_title:
                self.borrow_books.remove(book)
                return

    def borrow_book(self, book_title):
        for book in self.books[:]:
            if book.title == book_title:
                self.books.remove(book)
                self.borrow_books.append(book)
                return True
        return False

    def return_book(self, book_title):
        for book in self.borrow_books[:]:
            if book.title == book_title:
                self.borrow_books.remove(book)
                self.books.append(book)
                return True
        return False

    def available_books(self):
        return [book.title for book in self.books]

    def borrowed_books(self):
        return [book.title for book in self.borrow_books]


# --- code de test en dehors de la classe ---

library = Library()

book1 = Book("1984", "George Orwell", 1949)
book2 = Book("Le Petit Prince", "Antoine de Saint-Exupéry", 1943)

library.add_book(book1)
library.add_book(book2)

print("Disponibles:", library.available_books())

library.borrow_book("1984")
print("Disponibles après emprunt:", library.available_books())
print("Empruntés:", library.borrowed_books())

library.return_book("1984")
print("Disponibles après retour:", library.available_books())
print("Empruntés:", library.borrowed_books())
