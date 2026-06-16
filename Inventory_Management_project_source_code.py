import random

'''

Program open
Role Selection:
    System should allow the user to log in as either Owner or User
    If Owner 
        Add Items to Inventory { ‘Items’, ‘Prices’ , ‘Quantities’ }
        Remove Item { ‘Items’, ‘Prices’ , ‘Quantities’ }
        Update Item { ‘Items’, ‘Prices’ , ‘Quantities’ }
        View Inventory { ‘Items’, ‘Prices’ , ‘Quantities’ }
        View Users Details { ‘Items’, ‘Prices’ , ‘Quantities’ }
        View Report  total revenue report 
            { ‘ Total Items in Inventory ’, ‘Total Sold in Inventory’ }
        Exit

    Else: User
        Add to Cart
        Remove from Cart
        Modify Car
        View Cart
        Billing
        Exit


'''


# ----------------- Owner Functions ----------------- #
def menu():
    menu = ['1. Pizzas','2. Burgers','3. Rolls/Wraps','4. Beverages']
    for i in menu:
        print(i)

def add_item_inventory(pizzas, pizza_quantities, pizza_prices):
    item_name = input('Enter the Item Name: ')
    if item_name in pizzas:
        return 'Already in Inventory\n'
    else:
        quantity, price = map(int, input('Enter the Quantity and Price (separated by space): ').split())
        pizzas.append(item_name)
        pizza_quantities.append(quantity)
        pizza_prices.append(price)
        return 'Added Successfully\n'
        
def remove_item_inventory(pizzas, pizza_quantities, pizza_prices):
    item_name = input('Enter the Item Name: ')
    if item_name in pizzas:
        index = pizzas.index(item_name)
        pizzas.pop(index)
        pizza_quantities.pop(index)
        pizza_prices.pop(index)
        return 'Removed Successfully'
    else:
        return 'Not in Inventory\n'

def update_item_inventory(pizzas,pizza_quantities,pizza_prices):
    item_name = input('Enter the Item Name: ')
    if item_name in pizzas:
        index = pizzas.index(item_name)
        pizzas[index] = input('Enter the Modified Item: ')
        pizza_quantities[index] = int(input('Update the quantity: '))
        pizza_prices[index] = int(input('Update the price: '))
        return 'Updated Successfully'
    else:
        return 'Not in Inventory\n'

def view_item_inventory(pizzas,pizza_quantities,pizza_prices):
    for i in range(len(pizzas)):
        print(i+1, pizzas[i], pizza_quantities[i], pizza_prices[i], 'INR')

# ----------------- User Functions ----------------- #
def add_items_cart(pizzas, pizza_quantities,pizza_prices, amount,cart):
    add_item_to_cart = int(input('Enter Which Item you want to add (Respective code): ')) - 1
    if 0 <= add_item_to_cart < len(pizzas):
        quantity = int(input('Enter the quantity: '))
        if quantity <= pizza_quantities[add_item_to_cart]:
            amount += quantity*pizza_prices[add_item_to_cart]
            pizza_quantities[add_item_to_cart] -= quantity 
            cart.append((pizzas[add_item_to_cart], quantity, pizza_prices[add_item_to_cart]))
            return amount, 'Successfully Added to cart'
        else:
            return amount, f'{pizzas[add_item_to_cart]} Available Stock is {pizza_quantities[add_item_to_cart]}\n'
    else:
        return amount, 'Please enter valid code '

def remove_items_cart(amount, cart):
    if not cart:
        return cart, amount, "Your cart is empty."

    for i in range(len(cart)):
        item, qty, price = cart[i]
        print(i+1, item, qty, price, 'INR')

    remove_item_in_cart = int(input('Enter which Item to remove from the cart (1-based index): ')) - 1
    
    if remove_item_in_cart < 0 or remove_item_in_cart >= len(cart):
        return cart, amount, "Your option is not valid.\n"
    
    item_name, qty, price = cart[remove_item_in_cart]
    quantity = int(input('Enter the quantity to remove: '))
    
    if quantity >= qty:  
        amount -= qty * price
        cart.pop(remove_item_in_cart)
        return cart, amount, f'{item_name} removed completely from cart.\n'
    else:  
        amount -= quantity * price
        cart[remove_item_in_cart] = (item_name, qty-quantity, price)
        return cart, amount, f'{quantity} {item_name}(s) removed. Remaining: {qty-quantity}\n'

def view_cart(cart, amount):
    if not cart:
        print("Your cart is empty.")
    else:
        print("Items in your cart:")
        for i in range(len(cart)):
            item, qty, price = cart[i]
            print(i+1, item, qty, price, "INR")
        print("Total Amount:", amount, "INR")

# ----------------- Inventory ----------------- #
pizzas = ["Margherita","Farmhouse (loaded veggies)","Paneer Tikka Pizza","BBQ Chicken Pizza","Pepperoni Pizza"]
pizza_quantities = [15, 23, 8, 14, 9]
pizza_prices = [199, 299, 349, 399, 449]

burgers = ["Veggie Burger","Paneer Burger","Chicken Burger (crispy/grilled)","Double Cheeseburger","Mushroom Burger"]
burger_quantities = [19, 3, 5, 0, 6]
burger_prices = [149, 179, 199, 249, 199]

rolls_wraps = ["Veg Roll","Paneer Tikka Roll","Chicken Roll","Egg Roll","Shawarma Wrap"]
rolls_wraps_quantities = [10, 2, 2, 4, 0]
rolls_wraps_prices = [99, 149, 179, 129, 199]

beverages = ["Coke - 200ml","Pepsi - 200ml","Thums Up -210ml","Sprite - 250ml","Bottled Water -1Ltr","Cold Coffee - 250ml"]
beverage_quantities = [1, 18, 6, 1, 15, 20]
beverage_prices = [40, 40, 45, 40, 30, 99]

cart = []
amount = 0

users = ['Sakshi','Bhargav','Rama','Venkat']
client_id = ['A102','A103','A105','A207']
password = ['#sakshi','@bhargav12','@rama105','$Av207']

users_report = []
revenue_report = []

# ----------------- Main ----------------- #
while True:
    role_selection = int(input('Select your role (owner/user/Exit)-(1,2,3): '))
    if role_selection == 1:
        print('Welcome to Owner')
        while True:
            print('1. Add Items\n2. Remove Items\n3. Update\n4. View Items')
            print('5. View User Details\n6. View Report\n7. Exit')
            owner_action = int(input('Dear Owner, Choose Action 1 - 7: '))
            if owner_action == 1:  
                while True:
                    menu()
                    category = int(input('Select category to add items (1-4): '))
                    if category == 1:
                        print(add_item_inventory(pizzas, pizza_quantities, pizza_prices))
                        break
                    elif category == 2:
                        print(add_item_inventory(burgers, burger_quantities, burger_prices))
                        break
                    elif category == 3:
                        print(add_item_inventory(rolls_wraps, rolls_wraps_quantities, rolls_wraps_prices))
                        break
                    elif category == 4:
                        print(add_item_inventory(beverages, beverage_quantities, beverage_prices))
                        break
                    else:
                        print('Please Enter Valid Option\n')

            elif owner_action == 2:  
                while True:
                    menu()
                    category = int(input('Select category to Remove items (1-4): '))
                    if category == 1:
                        print(remove_item_inventory(pizzas, pizza_quantities, pizza_prices))
                        break
                    elif category == 2:
                        print(remove_item_inventory(burgers, burger_quantities, burger_prices))
                        break
                    elif category == 3:
                        print(remove_item_inventory(rolls_wraps, rolls_wraps_quantities, rolls_wraps_prices))
                        break
                    elif category == 4:
                        print(remove_item_inventory(beverages, beverage_quantities, beverage_prices))
                        break
                    else:
                        print('Please Enter Valid Option\n')
                
            elif owner_action == 3: 
                while True:
                    menu()
                    category = int(input('Select category to Update items (1-4) : '))
                    if category == 1:
                        print(update_item_inventory(pizzas,pizza_quantities,pizza_prices))
                        break
                    elif category == 2:
                        print(update_item_inventory(burgers,burger_quantities,burger_prices))
                        break
                    elif category == 3:
                        print(update_item_inventory(rolls_wraps,rolls_wraps_quantities,rolls_wraps_prices))
                        break
                    elif category == 4:
                        print(update_item_inventory(beverages,beverage_quantities,beverage_prices))
                        break
                    else:
                        print('Please Enter Valid Option\n')

            elif owner_action == 4: 
                while True:
                    menu()
                    category = int(input('Select category to view items (1-4) or 5 for all: '))
                    if category == 1:
                        view_item_inventory(pizzas,pizza_quantities,pizza_prices)
                        break
                    elif category == 2:
                        view_item_inventory(burgers,burger_quantities,burger_prices)
                        break
                    elif category == 3:
                        view_item_inventory(rolls_wraps,rolls_wraps_quantities,rolls_wraps_prices)
                        break
                    elif category == 4:
                        view_item_inventory(beverages,beverage_quantities,beverage_prices)
                        break
                    elif category == 5:
                        view_item_inventory(pizzas,pizza_quantities,pizza_prices)
                        print()
                        view_item_inventory(burgers,burger_quantities,burger_prices)
                        print()
                        view_item_inventory(rolls_wraps,rolls_wraps_quantities,rolls_wraps_prices)
                        print()
                        view_item_inventory(beverages,beverage_quantities,beverage_prices)
                        print()
                        break
                    else:
                        print('Please Enter Valid Option\n')

            elif owner_action == 5:
                print('User Id','User Name')
                for i in range(len(users)):
                    print(' ',client_id[i],' '*3,users[i], sep='')
                    
            elif owner_action == 6:
                if not users_report:
                    print("No purchases made yet.")
                else:
                    print("\n--- Revenue Report ---")
                    total_profit = 0
                    for i in range(len(users_report)):
                        print(f"User: {users_report[i]} | Purchased: {revenue_report[i]} INR")
                        total_profit += revenue_report[i]
                    print("-------------------------")
                    print("Total Profit:", total_profit, "INR\n")

            elif owner_action == 7:
                break
            else:
                print('Enter Valid Option\n')
        
    elif role_selection == 2:
        while True:
            customer = int(input('Dear Customer ..\nAre You New User, or Existing User\n1. New User\n2. Existing\nPlease Enter Code(1/2) : '))
            if customer == 2:
                user_id = input('\nEnter your ID: ')
                if user_id in client_id:
                    usr_index = client_id.index(user_id)
                    count = 0
                    while count < 3:
                        user_password = input('Enter Password: ')
                        if user_password == password[usr_index]:
                            print('Login Successful\n')
                            print(f'Welcome {users[usr_index]}\nHappy Shopping')
                            while True:
                                print('1. Add Items in cart\n2. Remove Items in cart\n3. View Items in Cart')
                                print('4. Billing Items\n5. Exit')
                                user_action = int(input('Choose the operation: '))
                                if user_action == 1: 
                                    menu()
                                    category = int(input('Select category to add items (1-4): '))
                                    if category == 1:
                                        view_item_inventory(pizzas,pizza_quantities,pizza_prices)
                                        amount, msg = add_items_cart(pizzas,pizza_quantities,pizza_prices,amount,cart)
                                        print(msg)
                                    elif category == 2:
                                        view_item_inventory(burgers,burger_quantities,burger_prices)
                                        amount, msg = add_items_cart(burgers,burger_quantities,burger_prices,amount,cart)
                                        print(msg)
                                    elif category == 3:
                                        view_item_inventory(rolls_wraps,rolls_wraps_quantities,rolls_wraps_prices)
                                        amount, msg = add_items_cart(rolls_wraps,rolls_wraps_quantities,rolls_wraps_prices,amount,cart)
                                        print(msg)
                                    elif category == 4:
                                        view_item_inventory(beverages,beverage_quantities,beverage_prices)
                                        amount, msg = add_items_cart(beverages,beverage_quantities,beverage_prices,amount,cart)
                                        print(msg)

                                elif user_action == 2: 
                                    cart, amount, msg = remove_items_cart(amount,cart)
                                    print(msg)

                                elif user_action == 3: 
                                    view_cart(cart, amount)

                                elif user_action == 4: 
                                    view_cart(cart, amount)
                                    print("Thank you for shopping!")
                                    if amount > 0:
                                        users_report.append(users[usr_index])
                                        revenue_report.append(amount)
                                    cart.clear()
                                    amount = 0

                                elif user_action == 5: 
                                    if amount > 0:
                                        view_cart(cart, amount)
                                        users_report.append(users[usr_index])
                                        revenue_report.append(amount)
                                    print('Thank you, Please visit again')
                                    cart.clear()
                                    amount = 0
                                    break
                                else:
                                    print('Please enter Valid operations from (1-5)')
                                
                        else:
                            count += 1
                            print('Incorrect password')
                            if count == 3:
                                print('Your Attempts are over\nPlease Re-Try..')
                                break
                        break
                    break
                else:
                    print('Your ID Not Found, Please Re-Enter')
                
            elif customer == 1:
                new_user = input('Enter your name: ').capitalize()
                new_password = input('Create a password (min 8 chars): ')
                if len(new_password) >= 8:
                    id_gnrtr = chr(random.randint(65,89)) + str(random.randint(121,566))
                    client_id.append(id_gnrtr)
                    users.append(new_user)
                    password.append(new_password)
                    print(f"Account created successfully! Your ID is {id_gnrtr}")
                    break
                else:
                    print('Your Password is less than 8 chars, Please Try Again')
            else:
                print('Enter the valid option\n1. New User | 2. Existing')

                
    elif role_selection == 3:
        print('Exit Successful')
        break
    else:
        print('Enter Valid Option')
