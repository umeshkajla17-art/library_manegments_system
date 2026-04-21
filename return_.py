from utils import issue_books, books
def return_book():
    if len(issue_books)==0 or all(i==0 for i in  issue_books.values()):
        print("No book has been issued")
    
    else:
        book_name = input("Enter book name that you want to return : ").upper()
        if book_name not in  issue_books.keys() :
            print("No such book has been issued")
        elif issue_books[book_name]==0 :
            print("All such book have returned")
        else:
            if book_name in issue_books and len(books)!=0:
                issue_books[book_name]-=1
                books[book_name]+=1
                print("Book returned successfully")
            elif book_name in issue_books and len(books)==0:
                issue_books[book_name]-=1
                books[book_name]=1
                print("Book returned successfully")
            else:
                print("No such book has been issued")