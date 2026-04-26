from utils import *

def show_books():
    if len(lib)==0:
        print("Sorry,Books are not available!")
    else:    
        print("--- Available Books---")
        for key,value in lib.items():
            print(key,":",value)

      
