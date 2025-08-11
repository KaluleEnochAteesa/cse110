
# Open the file in read mode
with open('hr_system.txt', 'r') as file:
    # Read each line in the file
    for line in file:
        # Split the line into a list of words
        words = line.split()
        # The name is the first word and the title is the third word
        name = words[0]
        title = words[2]
        # Print the name and title in the desired format
        print(f"Name: {name}, Title: {title}")
