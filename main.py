import pandas as pd
class Product:
    def __init__(self, name , price , category,quantity):
         self.name = name
         self.price = price
         self.category = category
         self.quantity = quantity

class Category: 
    def __init__(self, name):
        self.name = name
        
    def __repr__(self):
        return self.name

    


class Order:
    order_counter = 1

    def __init__(self,product,quantity):
        self.order_id = Order.order_counter
        Order.order_counter += 1
        self.product = product
        self.quantity = quantity
        self.total = self.product.price * self.quantity
        

    def view_order(self):
        print(f"order id :{self.order_id} product:{self.product.name} quantity :{self.quantity} totol ${self.total}")


class Cart:
    def __init__(self,product,quantity):
         self.quantity = quantity
         self.product = product
         

    def view_cart(self):
        total = self.product.price*self.quantity
        print(f'{self.product.name} ${self.product.price} quantity:{self.quantity} total:${total}')

    
#####################################################################################################################################################
def get_categories(products):
    return list(set([p.category for p in products]))

def manage_categories(category_list, products):
    while True:
        choice = int(input("1.add category\n2.update category\n3.delete category\n4.view products by category\n5.exit\n"))
        if choice == 1:
            name = input("enter category name: ")
            if name not in category_list:
                category_list.append(name)
                print(f"{name} added to our categories...")
            else:
                print(f"{name} already exists.")

        elif choice == 2:
            print("Categories:")
            for i, item in enumerate(category_list):
                print(f"{i}. {item}")

            idx = int(input("enter the index of category you want to update: "))
            if 0 <= idx < len(category_list):
                new = input("enter new name: ")
                old = category_list[idx]
                category_list[idx] = new
                # update products that used the old category
                for p in products:
                    if p.category == old:
                        p.category = new
                print(f"{old} updated to {new}")

        elif choice == 3:
            print("Categories:")
            for i, cat in enumerate(category_list):
                print(f"{i}. {cat}")
            idx = int(input("Enter index of category to delete: "))
            if 0 <= idx < len(category_list):
                del_name = category_list[idx]
                category_list.pop(idx)
                print(f"{del_name} deleted.")

        elif choice == 4:
            print("Categories:")
            for i, cat in enumerate(category_list):
                print(f"{i}. {cat}")
            idx = int(input("Enter index to view products: "))
            if 0 <= idx < len(category_list):
                selected_name = category_list[idx]
                print(f"Products in category '{selected_name}':")
                for p in products:
                    if p.category == selected_name:
                        print(f"{p.name} ${p.price} Qty:{p.quantity}")

        elif choice == 5:
            return


def start(df,products):#the main logic or starting is from this functiom.
    while True:
        user =int(input("1 for view products \n2.view category \n3.add to cart \n4.view cart \n5.order \n6.manage category   \n7.exit\nchoose what you want:"))

        if user == 1:
            for i,p in enumerate(products):
                print(f'{i} {p.name} ${p.price} {p.category} {p.quantity}')
            choose = int(input("are you want to add product then press 1 \n are you want to update product then press 2 \n are you want to delete product then press 3 \n to exit press 4\n"))
            if choose == 1:
                    name = input("enter product name:")
                    price = float(input("enter price of the product:"))
                    cat = input("enter category:")
                    qty = int(input("enter quantity:"))
                    new_product = Product(name,price,cat,qty)
                    products.append(new_product)
                    print(f"{name} is added successfully..")

            elif choose == 2:
                    select = int(input("enter index to update"))
                    if 0<= select <len(products):
                        col = input("what you want to update(name,price,category,quantity):").lower()
                        if col == "name":
                            products[select].name = input("enter new name:")
                        elif col =="price":
                            products[select].price = float(input("enter new price:"))
                        elif col =="category":
                            products[select].category = input("enter new category:")
                        elif col =="quantity":
                            products[select].quantity = input("enter new quantity:")
                    print("product updated successfully.")
            elif choose == 3:
                    select =int(input("enter index to delete:"))
                    if 0<= select < len(products):
                        rem = products.pop(select)
                        print(f"{rem.name} removed successfully.")
        elif user == 2:
            categories = df['category'].unique()
            for i,cat in enumerate(categories):
                print(f"{i+1}:{cat}")
            print("=======================")
        elif user == 3:
            for x,p in enumerate(products):
                print(f'{x}. {p.name} ${p.price} {p.category} {p.quantity} ')
        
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
                for i,item in enumerate(cart_list):
                    print(f"{i}",end=" ")
                    item.view_cart()
                print("===========================\n")
                user =int(input("1.to select product for order\n2.select product for remove from cart:"))
                if user == 1:
                    choice = int(input("enter index of product you want:"))
                    if 0<= choice <len(cart_list):
                        select_item = cart_list[choice]
                        new_order = Order(select_item.product,select_item.quantity)
                        my_order.append(new_order)
                        cart_list.pop(choice)
                        print("order successfull.")
                    
                elif user == 2:
                    choice = int(input("enter index of product you want:"))
                    if 0 <= choice < len(cart_list):
                        cart_list.remove(cart_list[choice])
                        print("remkoved from cart.")


        elif user ==5:
            if not my_order:
                print("order is empty")
            else:
                print("========my order========")
                for order in my_order:
                    order.view_order()
        
        elif user == 6:
            category_list = get_categories(products)
            manage_categories(category_list, products)

        elif user == 7:
            print("thankyou for shopping...")
            return
    
        else:
            print("Invalid choice. Please try again.")
# load data from csv file
def Load_products():
    df = pd.read_csv("shop.csv")
    products = []
    for _, row in df.iterrows():
         p = Product(row['name'], row['price'], row['category'], row['quantity'])
         products.append(p)
    
    return df,products

# main program
my_order =[]
cart_list = []
df,products =Load_products()
start(df,products)

