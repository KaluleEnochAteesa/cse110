#i added a receipt at the end of the program that thanks the user with their name on it
# i added color to the receipt also i put some loops if the user didnt type an item ,used class and objects
#also used a tuple instead of two lists ,to sync items and prices


class ShoppingCart:#defining class shopping cart containing objects
    def __init__(self):#  special method , is automatically called when an object of the class is created
        self.items = []# makes items an object of shopping  cart initially an empty list
                        #'self' accesses variables and methods associated with the class.
        
    def add_item(self, item, price):#method takes an item name and price as parameters and 
        self.items.append((item, price))#adds them as a tuple to the items list. It then prints 
        print(f"'{item}' has been added to the cart.\n")#a message indicating that the item has been added to the cart.

    def view_cart(self):#The view_cart method prints all the items in the cart 
        print("The contents of the shopping cart are:")#along with their prices. 
        for i, (item, price) in enumerate(self.items, start=1):#The enumerate function is used to get the index and  
            print(f"{i}. {item} - ${price:.2f}")#value of each item in the items list.
        print()

    def remove_item(self, item_number):#removes an item from the items list based on its position. The pop method 
        self.items.pop(item_number - 1)#removes the item at the specified index.  we subtract 1 from the 
        print("Item removed.\n")#item_number because list indices in Python start at 0.

    def compute_total(self):#method calculates the total price of all the items in the cart. It uses a 
        total = sum(price for item, price in self.items)#generator expression to iterate over the 
        print(f"The total price of the items in the shopping cart is ${total:.2f}\n")#items list and 
        return total#sum up the prices. It then prints the total price and returns it.

    def print_receipt(self, name, total):#method prints a receipt for the user. It 
        print(f"\n\u001b[34;1mReceipt for {name}:")#includes the user’s name, the items in the 
        for i, (item, price) in enumerate(self.items, start=1):#cart with their 
            print(f"{i}. {item} - ${price:.2f}")#prices, and the total price. 
        print(f"Total: ${total:.2f}")#It ends with a thank you message.
        print(f"\nThank you for your purchase, {name}!\u001b[0m")

def main():# function starts by welcoming then asking the user for their name 
    print('           \u001b[34;1m Welcome to the Shopping Cart Program!\n\u001b[0m')#and creating 
    name = input("\u001b[34;1mPlease enter your name:  \u001b[0m")#a new ShoppingCart object.
    cart = ShoppingCart()

    while True:# start of a loop that continues until the user chooses to 
        print("\nPlease select one of the following:")#quit. It prints 
        print("1. Add item")#a menu of actions and asks the user to 
        print("2. View cart")#choose one.
        print("3. Remove item")
        print("4. Compute total")
        print("5. Quit")
        action = input("Please enter an action: ")

        if not action.isdigit() or int(action) not in range(1, 6):#checks if the user’s input is a valid 
            print("\u001b[31mInvalid action. Please enter a number between 1 and 5.\n\u001b[0m")#action number. If not,
            continue# it prints an error message and continues with the next iteration of the loop.

        action = int(action)# line converts the user’s input to an integer.

        if action == 1:#If the user chooses action 1, the program asks for the name and price of an item 
            item = input("What item would you like to add? ")#to add to the cart. It checks if the item 
            if not item.strip():#name is not empty and if the price is a positive number. If the inputs 
                print("\u001b[31mInvalid item. Item name cannot be empty.\n\u001b[0m")#are valid, it adds the item to 
                continue                                          #the cart.
            price = input(f"What is the price of '{item}'? ")
            if not price.replace('.', '', 1).isdigit() or float(price) < 0:
                print("\u001b[31mInvalid price. Please enter a positive number.\n\u001b[0m")
                continue
            price = float(price)
            cart.add_item(item, price)

        elif action == 2:#If the user chooses action 2, the program displays the contents of the cart.
            cart.view_cart()

        elif action == 3:#If the user chooses action 3, the program asks for the number of an item to
            item_number = input("Which item would you like to remove? ")# remove from the cart. It 
            if not item_number.isdigit() or int(item_number) not in range(1, len(cart.items) + 1):#checks 
                print("\u001b[31mInvalid item number. Please enter a valid item number.\n\u001b[0m")#if the item number is 
                continue                              #a valid index in the items list. If the input is 
            item_number = int(item_number)            #valid, it removes the item from the cart.
            cart.remove_item(item_number)

        elif action == 4:#If the user chooses action 4, the program calculates and displays the total
            total = cart.compute_total()# price of the items in the cart.

        elif action == 5:#If the user chooses action 5, the program calculates the total price, 
            total = cart.compute_total()#prints a receipt, and breaks out of the loop to 
            cart.print_receipt(name, total)#end the program.
            break

if __name__ == "__main__":#This is the entry point of the program. If the script is run directly 
    main()#(not imported as a module), it calls the main function to start the program. 
# If the script is imported as a module, the main function is not called, allowing other scripts to use the ShoppingCart class without running the interactive program.