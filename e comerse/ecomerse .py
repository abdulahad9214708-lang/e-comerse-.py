print("Welcome to my ecomerse store")

class Product:

    def __init__(self , product_name , price , category):
        self.product_name = product_name 
        self.price = price
        self.category = category

product1 = Product("keyboard" , 500 , "elsetronics")
product2 = Product("mouce" ,    200 , "elsetronics")
product3 = Product("cpu" ,      9000 , "elsetronics")
product4 = Product("ram" ,      2000, "elsetronics")
product5 = Product("SSD" ,      4000, "elsetronics")
product6 = Product("graphic card" , 20000 , "elsetronics")
product7 = Product("ac cooler" ,    3000 , "elsetronics")
product8 = Product("masager" ,      5000 , "elsetronics")
product9 = Product("airbuds" ,      3000 , "elsetronics")
product10 = Product("headphones" ,  2000 , "elsetronics")

all_products = [product1 , product2 , product3 , product4 , product5,
                product6 , product7 , product8 , product9 , product10]

class Cart:

    def __init__(self):
        self.cart_item = []

    def add_to_cart(self, product):
        self.cart_item.append(product)

    def calculate_total(self):
        total = 0

        for product in self.cart_item:
            total += product.price

        return total
    
cart1 = Cart()

class Customer:
    def __init__(self , customer_name , customer_id , email):
        self.customer_name = customer_name
        self.customer_id   = customer_id
        self.email         = email

class Order:
    def __init__(self , customer , cart ):
        self.customer = customer 
        self.cart = cart
        self.status = "Pending"

class Checkout:
    def __init__(self , customer , order):
        self.customer = customer
        self.order = order
        self.payment_method = None
        self.is_confermed = False

    def payment(self , method):
        self.payment_method = method
        print("payment method is selected:" , method)

    def conferm_order(self):

        if self.payment_method is None:
            print("please select a payment method first")
        else:
            self.is_confermed = True
            self.order.status = "Confirmed"
            print("Order confirmed successfully!")

while True:
    print("1 - View products")
    print("2 - add to cart")
    print("3 - checkout")
    print("4 - exit")

    choice = int(input("chose an option number:"))

    if choice == 1:
        for products in all_products:
            print('____________PRODUCTS_____________')

            print("product name:" , products.product_name)
            print("price:" ,        products.price)
            print("category:" ,     products.category)
            
    elif choice == 2:
        while True:
            product_name = input("Which product do you want to buy: ")
            selected_product = None

            for product in all_products:
                if product.product_name.lower() == product_name.lower(): 
                    selected_product = product                           
                    break 

            if selected_product is not None:
                cart1.add_to_cart(selected_product)
                print("Product added successfully!")

            else:
                print("Product not found!")

            contin = input("Do you want to add more products (yes/no): ")

            if contin.lower() == "no":
                break

    elif choice == 3:
        name = str(input("What is your name:"))
        customer_id = 101
        email = input("Enter your email: ")
        customer1 = Customer(name , customer_id , email)

        order1 = Order(customer1 , cart1)
        print("customer name:" , order1.customer.customer_name)
        print("order status:", order1.status)
        print("total price:", order1.cart.calculate_total())

        checkout1 = Checkout(customer1 , order1)
        checkout1.payment("Cash on delivery")
        checkout1.conferm_order() 

        
    elif choice == 4:
        print("thanks for visiting my store!")
        break
    else:
         print("plese chose numbers (1 ,2 ,3 ,4 )")