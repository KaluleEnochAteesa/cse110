#the program calculates subtotal price without tax and people are integers and prices are floats
child_meal = float ( input("What is the price of a child's meal?"))
adult_meal = float ( input("What is the price of an adult's meal?"))
children = int(input("How many children are there?"))
adults = int(input("How many adults are there?"))
print()
children_total = child_meal * children
adult_total = adult_meal * adults
subtotal = children_total + adult_total
print(f'Subtotal: ${subtotal}')                      