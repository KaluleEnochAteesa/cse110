# List of people
people = [
    "Stephanie 36",
    "John 29",
    "Emily 24",
    "Gretchen 54",
    "Noah 12",
    "Penelope 32",
    "Michael 2",
    "Jacob 10"
]

# Initialize variables to keep track of the youngest person
youngest_age = float('inf')
youngest_person = ""

# Iterate through the list
for person in people:
    # Display each string to the screen
    print(person)
    
    # Split the string into a name and age
    name, age = person.split()
    age = int(age)
    
    # Print name and age to the screen
    print("Name:", name)
    print("Age:", age)
    
    # Check if this person is the youngest
    if age < youngest_age:
        youngest_age = age
        youngest_person = name

# Print the name of the youngest person
print("The youngest person is", youngest_person, "with the age of", youngest_age)
