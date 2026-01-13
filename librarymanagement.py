class Book:
    def __init__(self, name , bookid , author):
        self.name = name
        self.bookid = bookid
        self.author = author
        self.isavailable = True
    def displayAllBooks(self):
        return f'book {self.name} and id {self.bookid}'
class storage():
    #here we store all book info in object so that we can perform operation on it
    def __init__(self):
        self.dist ={}
        self.books = []
    #here we add item in object
    def additem(self , book):
        self.dist[book.bookid] = book
        # print(f'{book.name} added to store')

    def listBook(self):
        print('---Available book are in labrary--')
        for x in self.dist.values():
           if x.isavailable:
            print(x.bookid,'-',x.name)
    #here we can issues many books
    def issued(self):
        
        while True:
           user = input("enter books id (type 'y' to end)")
         
           if user.lower() == "y":
                break
           user = int(user)       
           if user in self.dist:    # if 101 in 101 =true
                book = self.dist[user]   # 101 = book
                if book.isavailable:
                 book.isavailable = False
                 self.books.append(book)   # [101]

                 print(f'book issued')
           else:
               print("book not present")

        print("issued books--")    
        for x in self.books:  
          print("-", x.name)
           
   #here we return book and add to book list
    def ReturnBook(self):
        while True:
           user = input("enter books id you want to return (type 'y' to end)")
         
           if user.lower() == "y":
                break
           user = int(user)       
           if user in self.dist:    # if 101 in 101 =true
                book = self.dist[user]   # 101 = book
                if not book.isavailable:
                 book.isavailable = True
                 print(f'{book.name} return sucessfully')
           else:
               print("book not found") 
        
        
obj_book = Book("dsa",101,"pradeed")
obj_book1 = Book("algo",102,"mukesh")
obj_book2 = Book("ada",103,"adeel")
obj_book3 = Book("opps",104,"afreen")
# print(obj_book.displayAllBooks())
obj_store = storage()
obj_store.additem(obj_book)
obj_store.additem(obj_book1)
obj_store.additem(obj_book2)
obj_store.additem(obj_book3)

#here we create a menu what task you want to do
while True:
    print("--choose any--")
    print("1. List Books")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Exit")
    
    choice = input("enter choice: ")
    if choice == "1":
        obj_store.listBook()
    elif choice == "2":
        obj_store.issued()
    elif choice == "3":
        obj_store.ReturnBook()
    elif choice == "4":
        print("Exiting Library System")
        break
    else:
        print("Invalid choice")

