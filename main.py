from add_books import add
from issue_books import issue
from show_books import show
from return_ import return_book

def library():
    print("Welcome to the SOURCE CODE LIBRARY !")
    while True: 
        print("\n1. Add Book")
        print("2. Show Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")
        choice = input("Please select a option: ")
        if choice.isdigit():
            choice=int(choice)
            if choice==1:   add()
            elif choice==2: show()
            elif choice==3: issue()
            elif choice==4: return_book()
            elif choice==5: 
                print("Thanks for visiting SOURCE CODE LIBRARY.")
                break
            else:
                print("Invalid option , Please enter a valid option")
        else:
               print("Invalid option , Please enter a valid option")
library()
