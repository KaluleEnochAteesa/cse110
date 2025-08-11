

numbers = []
number = None
print('Enter a list of numbers, type 0 when finished.')


while number != 0 :
    number = float(input('Enter number:  '))
    if number != 0 :
        numbers.append(number)

total = sum(numbers)
print(total)

length_numbers = len(numbers)
average = total/length_numbers
print('The average is :' + str(average) )

maximum_number = max(numbers)
least_number = min(numbers)
print(f'The largest number is: {maximum_number}')

order = sorted(numbers)
 
print('The sorted list is:')
for i in range(len(numbers)):
    print(order[i])

for i in range(len(numbers)):

    if order[i] > 0:
        small= order[i]
        break
print(f'The smallest positive number is:{small}')





