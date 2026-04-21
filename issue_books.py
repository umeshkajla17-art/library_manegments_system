from utils import books, issue_books
def issue():
    if len(books)==0:
        print("Sorry ,This time no book available.")
    else:
        book_name = input("Write the name of book you want : ").upper()
        if book_name not in books.keys():
            print("Sorry , this book not available")
        elif books[book_name]==0:
            print("Sorry , currently this book not available")
        elif book_name in books and len(issue_books)==0:
            books[book_name]-=1
            issue_books[book_name]=1
            print("Book assigned successfully")
        elif book_name in books and book_name not in issue_books.keys():
             books[book_name]-=1
             issue_books[book_name]=1
             print("Book assigned successfully")
        elif book_name in books :
            books[book_name]-=1
            issue_books[book_name]+=1
            print("Book assigned successfully")
        else:
            print("Sorry ,The book you wanted is not available.")