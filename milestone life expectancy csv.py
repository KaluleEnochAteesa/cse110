with open('life-expectancy.csv', 'r') as file:
    # Read each line in the file
    for line in file:
        # Split the line into a list of words
        words = line.split()
        # The country is the first word and the year is the third word
        country = words[0]
        year = words[2]
        # Print the country and year in the desired format
        print(f"Name: {country}, Title: {year}")