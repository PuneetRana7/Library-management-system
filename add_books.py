from utils import books

def add():
    book_name = input("Enter book name: ").upper()

    books[book_name] = "Available"
    print("Book Added:", book_name)