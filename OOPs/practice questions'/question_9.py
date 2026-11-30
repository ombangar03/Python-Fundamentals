""""Level 2: Shopping Cart
Let's combine classes, encapsulation, and object interaction.

Create a Product class with:
- name
- price
- Private attribute __stock
Methods:
- get_stock() – returns available stock.
- purchase(quantity) – reduces stock if sufficient.
- restock(quantity) – increases stock if quantity is positive.
Create a ShoppingCart class with:
- A private list __items = [].
- add_product(product, quantity) – purchases the product and adds it to the cart if successful.
- display_cart() – displays the products and quantities added.
Test scenario:
- Product: Laptop, price ₹50,000, stock 5.
- Add 2 laptops to cart.
- Display cart.
- Display remaining product stock.
Expected remaining stock: 3.

Important: The ShoppingCart object must work with a Product object. 
This is called composition/object interaction."""


class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.__stock = stock

    def get_stock(self):
        return self.__stock

    def purchase(self, quantity):
        if quantity > 0 and self.__stock >= quantity:
            self.__stock -= quantity
            return True
        else:
            return False

    def restock(self, quantity):
        if quantity > 0:
            self.__stock += quantity


class ShoppingCart:
    def __init__(self):
        self.__items = []

    def add_product(self, product, quantity):
        
        if not product.purchase(quantity):
            print("Failed to add product, Insufficient stock or invalid quantity")
            return 

        for item in self.__items:
            #check whether the product already exists in the cart
            if item[0] == product:
                # if it exist: update the quantity
                item[1] += quantity
                print(f"Updated {product.name} quantity to {item[1]}")
                return True

        # if it doesnt exists: Add a new entry (using a mutable list  [product, quantity]))
        self.__items.append([product, quantity])
        print(f"Added {quantity} X {product.name} to cart")
            
            
        
        
    def display_cart(self):
        if not self.__items:
            print("Your cart is empty")
            return

        print("shopping cart")
        for product, quantity in self.__items:
            print(f"{product.name}, {quantity}")


laptop = Product("Laptop", 50000, 5)

cart = ShoppingCart()

cart.add_product(laptop, 2)
cart.display_cart()

print(f"Remaining {laptop.name} stock: {laptop.get_stock()}")


cart.add_product(laptop, 2)
cart.add_product(laptop, 1)

cart.display_cart()

    