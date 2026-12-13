class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(book.title, "added successfully")

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(book.title, "removed successfully")
        else:
            print("Book not found")

    def list_books(self):
        if not self.books:
            print("No books in library")
        else:
            for book in self.books:
                print(book.title, "by", book.author)

    def find_book(self, title):
        for book in self.books:
            if book.title == title:
                print("Book found:", book.title)
                return book
        print("Book not found")
        return None

    def borrow_book(self, title):
        book = self.find_book(title)
        if book:
            self.books.remove(book)
            print("Borrowed:", book.title)
            return book

    def return_book(self, book):
        self.books.append(book)
        print("Returned:", book.title)


l = Library()
b1 = Book("The Great Gatsby", "F. Scott Fitzgerald")
b2 = Book("To Kill a Mockingbird", "Harper Lee")
b3 = Book("1984", "George Orwell")
b4 = Book("Pride and Prejudice", "Jane Austen")
l.add_book(b1)
l.add_book(b2)
l.add_book(b3)
l.add_book(b4)
l.list_books()
borrowed = l.borrow_book("1984")
if borrowed:
    l.return_book(borrowed)
l.find_book("To Kill a Mockingbird")