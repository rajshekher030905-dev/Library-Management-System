from utils import *
def add_books():
    global book_id

    book_name= input("Enter the book name to be added:").strip().upper()
    if book_name in lib.values():
        print("Already exist!")
        return
    
    lib[book_id]=book_name
    book_id += 1
    
    print(f"'{book_name}' is succesfully added")


