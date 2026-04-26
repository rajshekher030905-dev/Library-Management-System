from utils import lib,issued_books


def return_books():
    book = input("Enter the return book name :").strip().upper()
    for key,value in issued_books.items():
        if value==book:
            lib[key]=value
            del issued_books[key]
        
            print(f"'{book}' has been succesfully returned.")
            return
        else :
            print(f"'{book}' was not being issued.")
          
