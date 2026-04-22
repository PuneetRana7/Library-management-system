from utils import books

def issue():
    book_name = input("Enter book name: ").upper()

    if book_name in books and books[book_name] == "Available":
        student = input("Enter student name: ")
        days = int(input("Enter number of days: "))

        books[book_name] = "Issued"
        print("Book issued to", student)
    else:
        print("Book not available")