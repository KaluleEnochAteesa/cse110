
def shopping_cart():#defining shopping_cart as function to contain all code for the shopping program
    cart = []#get empty list

    while True:#ask for input till input quit
        print("Welcome to the Shopping Cart Program!\n")
        print("Please select one of the following:")
        print("   1. Add item")
        print("   2. View cart")
        print("   3. Remove item")
        print("   4. Compute total")
        print("   5. Quit")
        action = input("Please enter an action: ")#store choice as number

        if action == '1':#choice 1
            item = input("What item would you like to add? ")
            cart.append(item)#add item to cart
            print(f"'{item}' has been added to the cart.\n")#notify that item added

        elif action == '2':#choice 2
            print("The contents of the shopping cart are:")
            for item in cart:#print items in cart
                print(item)
            print()

        elif action == '5':#choice 5  for end
            print("Thank you. Goodbye.")
            break #end loop of while

        else:#input integer 1-5 error message
            print("Invalid action. Please enter a number between 1 and 5.\n")

shopping_cart()#start program

