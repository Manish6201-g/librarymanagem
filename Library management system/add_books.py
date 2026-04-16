from utils import books

def add_books():
    book=input("Enter book name:").upper()
    qty=int(input("enter quantity of a book: "))

    if book in books:
        books[book] += qty
    else:
        books[book] = qty
    print("Books added successfully")
