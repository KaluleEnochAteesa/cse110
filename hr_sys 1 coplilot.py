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
        # Calculate the monthly salary
        monthly_salary = annual_salary / 12
        # Print the name, ID, title, and monthly salary in the desired format
        print(f"{name} (ID: {id}), {title} - ${monthly_salary:.2f}")
