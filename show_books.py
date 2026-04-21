from utils import books
def show():
    if len(books)==0:   print("Sorry,this time no book available in  library.Thanks for visiting SOURCE CODE LIBRARY.")
    else:
        print("These books availble in libraray :")
        for a,b in books.items():
            print(a,"-",b)