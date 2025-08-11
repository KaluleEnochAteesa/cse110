#the program calculates subtotal price without tax and people are integers and prices are floats
#i added a receipt at the end of the program to summarize the buyers costs
child_meal = float ( input("What is the price of a child's meal?"))
adult_meal = float ( input("What is the price of an adult's meal?"))
children = int(input("How many children are there?"))
adults = int(input("How many adults are there?"))
print()
children_total = child_meal * children
adult_total = adult_meal * adults
subtotal = children_total + adult_total
print(f'Subtotal: ${subtotal:.2f}')
print()   
tax = float(input("What's the sales tax rate? "))
sales_tax = (tax * subtotal) / 100
print(f'Sales tax : ${sales_tax:.2f}')
total_cost = sales_tax + subtotal
print(f'Total : ${total_cost:.2f}')
print()
amount = float(input('What is the payment amount?'))
balance = amount - total_cost
print(f'Change : ${balance:.2f}')
print()
print("------------------------------------------------------------------")
print('****************Your receipt*****************************')
print()
print(f'Adults:{adults:15}        Children : {children}')
print(f'Prices:${adult_meal:15}   Prices : ${child_meal}')
print(f'Totals:${adult_total:15}  Totals: ${children_total}')
print(f'Subtotal:${subtotal:13}   Tax rate {tax}%')
print(f'Sales tax:${sales_tax:12} Total :${total_cost}')
print(f'Amount paid:${amount:10}  Balance : ${balance}')
print('****************Thanks so much**************************')
print()
print('------------------------------------------------------------------------')