# Library Management System
# infinite loop pe kaam hoga 
from add_books import add_books
from show_books import show_books
from issue_books import issue_books
from return_books import return_books


def library ():
    while True:
        print("1. Add book")
        print("2. show book")
        print("3. Issue  book")
        print("4. Return book")
        print("5. Exit")

        choice = int(input("Enter the option in (1-5):"))

        if choice == 1:
            add_books()
        elif choice == 2:
            show_books()
        elif choice == 3:
            issue_books()
        elif choice == 4:
            return_books()
        elif choice ==  5 :
            print("exiting")
            break  

        else:
            print("Invalid choice.Try again!!!")
library()

