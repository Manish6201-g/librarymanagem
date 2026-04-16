from utils import books,issue_books_record

def returnbook():
    id=int(input("Enter id: "))
    book=input("Enter the name of the book you want to return: ")
    if id in issue_books_record and book in issue_books_record[id]:
        issue_books_record[id].remove(book)
        if book in books:
            books[book]+=1
        else:
            books[book]=1
        
        if len (issue_books_record[id])==1:
            del issue_books_record[id]
        print("book returned")
    else:
        print("chala jaa bsdk")

