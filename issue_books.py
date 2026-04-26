from  utils import lib, issued_books

def issue_books():
    book = input("Enter the name of book: ").strip().upper()
    for key,value in lib.items():
        if value == book:
           issued_books[key]=value
           del lib[key]
           print(f"'{book}' has been issued!")
           return

    else:
            print("Sorry!,Book is not available.")



