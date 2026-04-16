from display import show_books
from add_books import add_books
from issue import issue_book
from return_book import returnbook

def library():
    while True:
        print("\n1.Add 2.Show 3.Issue 4.Return 5.Exit")
        ch=int(input("Enter choice: "))

        if ch==1:
            add_books()
        elif ch==2:
            show_books()
        elif ch==3:
            issue_book()
        elif ch==4:
            returnbook()
        elif ch==5:
            break
        else:
            ("aye pagal aurat!")
library()