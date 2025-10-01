import pandas as pd
class Product:
    def __init__(self, name , price , category,quantity):
         self.name = name
         self.price = price
         self.category = category
         self.quantity = quantity
    def view_product():
        pass

    def add_product():
        pass

    def update_product():
        pass


class Category: 
    def __init__(self, name):
        self.name = name
        self.product = []

    def view_category(self):
        print(f'category :{self.name}')
        if self.product:
             for i in self.product:
                  print(f'{self.name}')

    def add_category(self,product):
        self.product.append(product)
    

    def update_category(self):
        user = input(self.category,"\n which one you want to update:")
        print(user)

class Order(Product):
    def __init__(self, order_id,product,quantity,total_price):
         self.order_id = order_id
         self.product = product
         self.quantity = quantity
         self.total_price = total_price

    def view_order(self):
        print(self.order_id,self.product,self.quantity,self.total_price)


class Cart:
    def __init__(self,product,quantity):
         self.quantity = quantity
         self.product = product
         

    def view_cart(self):
        total = self.product.price*self.quantity
        print(f'{self.product.name} ${self.product.price} quantity:{self.quantity} total:${total}')

    
####################################################################
def start(df,products):
    while True:
        user =int(input("1 for view products \n2.view category \n3.add to cart \n4.view cart \n5.order \n6.exit\nchoose what you want:"))

        if user == 1:
            for p in products:
                print(f'{p.name} ${p.price} {p.category} ')

        elif user == 2:
            categories = df['category'].unique()
            for i,cat in enumerate(categories):
                print(f"{i+1}:{cat}")

        elif user == 3:
            for p in products:
                print(f'{p.name} ${p.price} {p.category} {p.quantity} ')
        
            user = input("enter product name:")   
            select_product = None
            for p in products:
                if p.name.lower() == user.lower():
                    select_product = p
                    break
            if select_product is None:
                print("product not found...")
            else:
                quantity = int(input("enter quantity:"))
                if quantity <= select_product.quantity:
                    cart_item = Cart(select_product,quantity)
                    cart_list.append(cart_item)
                    select_product.quantity -= quantity
                    print(f"added {quantity} x  {select_product.name} to cart.")

                else:
                    print(f'only {select_product.quantity} stock available.')

        elif user == 4:
            if not cart_list:
                print("cart is empty..")

            else:
                print("\n=========your cart=========")
                for item in cart_list:
                    item.view_cart()
                print("===========================\n")
                user =int(input("1.to select products :"))
                if user == 1:
                    choice = list(map(int,input("enter index of product you want(comma for seperate):")))

        elif user ==5:
            if not cart_list:
                print("cart is emp")
        elif user == 6:
            print("thankyou for shopping...")
            return
    
        else:
            print("Invalid choice. Please try again.")
# load data
def Load_products():
    df = pd.read_csv("shop.csv")
    products = []
    for _, row in df.iterrows():
         p = Product(row['name'], row['price'], row['category'], row['quantity'])
         products.append(p)
    
    return df,products

# main program
cart_list = []
df,products =Load_products()
start(df,products)

