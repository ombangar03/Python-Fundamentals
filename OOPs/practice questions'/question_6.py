"""Create a Library Management System
Create a class called Book.

Requirements:
1. Create a constructor accepting:
   - title
   - author
   - price
   - available_copies
2. Make price and available_copies private attributes.
3. Create these methods:
   - display_details() – displays book information.
   - get_price() – returns the book price.
   - borrow_book() – decreases available copies by 1.
   - return_book() – increases available copies by 1.
4. Add validation:
   - Cannot borrow if available copies are zero.
   - Cannot return a book if the return would make available copies exceed the original stock."""



class Book:
    def __init__(self, title, author, price, available_copies):
        self.title = title
        self.author = author
        self.__price = price
        self.__available_copies = available_copies
        self.__total_copies = available_copies

    def display_details(self):
        print("Book:", self.title)
        print("Author:",self.author)
        print("Price:",(self.get_price())) 
        print("Available Copies:", (self.get_available_copies()))

    def borrow_book(self):
        if self.__available_copies > 0:
            self.__available_copies -= 1
            print("Book borrowed successfully")
        else:
            print("No copies are available")

    def return_book(self):
        if self.__available_copies < self.__total_copies :
            self.__available_copies += 1
            print("Book returned successfully.")
        
        else: 
            print("Cannot return the book")

    def purchase_book(self, quantity):
        if quantity > 0:
            self.__available_copies += quantity
            self.__total_copies += quantity
            print("Books purchased successfully")
        
        else: 
            print("Quantity must be greater than zero")
        

    def get_price(self):
        return self.__price
    
    def get_available_copies(self):
        return self.__available_copies 



    

# book = Book("Python Basics", "John", 500, 5)

# book.display_details()

# book.borrow_book()
# book.borrow_book()
# book.borrow_book()

# book.purchased_book(5)
# print("Available Copies:", book.get_available_copies())

# book.return_book()

# print("Available Copies:", book.get_available_copies())



book = Book("Python Basics", "John", 500, 5)

book.borrow_book()
book.borrow_book()
book.purchase_book(3)
book.return_book()