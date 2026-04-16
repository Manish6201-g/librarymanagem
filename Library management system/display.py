from utils import books,issue_books_record

def show_books():
    print("\nBooks:")
    for i in books:
        print(i,":",books[i])

def show_issued():
    print("\nissued:")
    for i in issue_books_record:
        print("ID",i,"->",issue_books_record[i])