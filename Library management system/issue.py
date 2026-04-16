from utils import books,issue_books_record

def issue_book():
    id=int(input("Enter id of student: "))
    student=input("Enter name of student: ")
    book=input("Enter book name you want to issue:")

    if book not in books or books[book]==0:
        print("Sorry book abhi available nahi hai")
        return
    
    if id in issue_books_record:
        if len(issue_books_record[id])==2:
            print("sirf 2 books allowed hai ab kya nagmani leke manega")
            return
        issue_books_record[id].append(book)
    else:
        issue_books_record[id]=[student,book]
        books[book]-=1
        if books[book]==0:
            del books[book]
        print("book issued!")