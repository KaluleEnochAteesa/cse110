# Open the file in read mode
with open('hr_system.txt', 'r') as file:
    # Read each line in the file
    for line in file:
        # Split the line into a list of words
        words = line.split()
        # The name is the first word, the ID is the second, the title is the third, and the annual salary is the fourth
        name = words[0]
        id = words[1]
        title = words[2]
        annual_salary = int(words[3])
        # Calculate the paycheck amount (assuming they are paid twice a month)
        paycheck_amount = annual_salary / 24
        # If the title is 'Engineer', add a bonus of $1000 to the paycheck amount
        if title == 'Engineer':
            paycheck_amount += 1000
        # Print the name, ID, title, and paycheck amount in the desired format
        print(f"{name} (ID: {id}), {title} - ${paycheck_amount:.2f}")
