#I made the program to open file in read mode 'r' and printed at the end a list of countries
#that where happiest to live in because they had a life expectancy above 50 years, and were printed in color blue
# Open the file
with open('life-expectancy.csv', 'r') as file:
    # Skip the header
    next(file)

    # Initialize min and max life expectancy
    min_life_expectancy = float('inf')
    max_life_expectancy = float('-inf')
    min_life_expectancy_year = ''
    max_life_expectancy_year = ''
    min_life_expectancy_country = ''
    max_life_expectancy_country = ''

    # Initialize variables for the year of interest
    year_of_interest = int(input("Enter the year of interest: "))
    total_life_expectancy = 0
    count = 0
    min_life_expectancy_year_of_interest = float('inf')
    max_life_expectancy_year_of_interest = float('-inf')
    min_life_expectancy_country_year_of_interest = ''
    max_life_expectancy_country_year_of_interest = ''

    # Initialize a list to store the happiest countries
    happiest_countries = []

    # Iterate through each line in the file
    for line in file:
        # Split the line into parts
        parts = line.split(',')

        # Get the country, year and life expectancy
        country = parts[0]
        year = int(parts[2])
        life_expectancy = float(parts[3])

        # Update min and max life expectancy
        if life_expectancy < min_life_expectancy:
            min_life_expectancy = life_expectancy
            min_life_expectancy_year = year
            min_life_expectancy_country = country

        if life_expectancy > max_life_expectancy:
            max_life_expectancy = life_expectancy
            max_life_expectancy_year = year
            max_life_expectancy_country = country

        # If the year is the year of interest, update the relevant variables
        if year == year_of_interest:
            total_life_expectancy += life_expectancy
            count += 1

            if life_expectancy < min_life_expectancy_year_of_interest:
                min_life_expectancy_year_of_interest = life_expectancy
                min_life_expectancy_country_year_of_interest = country

            if life_expectancy > max_life_expectancy_year_of_interest:
                max_life_expectancy_year_of_interest = life_expectancy
                max_life_expectancy_country_year_of_interest = country

            # If the life expectancy is above 50, add the country to the list of happiest countries
            if life_expectancy > 50:
                happiest_countries.append(country)

    # Calculate the average life expectancy for the year of interest
    average_life_expectancy_year_of_interest = total_life_expectancy / count if count > 0 else 0

    # Print the results
    print(f'The overall max life expectancy is: {max_life_expectancy} from {max_life_expectancy_country} in {max_life_expectancy_year}')
    print(f'The overall min life expectancy is: {min_life_expectancy} from {min_life_expectancy_country} in {min_life_expectancy_year}')
    print(f'\nFor the year {year_of_interest}:')
    print(f'The average life expectancy across all countries was {average_life_expectancy_year_of_interest}')
    print(f'The max life expectancy was in {max_life_expectancy_country_year_of_interest} with {max_life_expectancy_year_of_interest}')
    print(f'The min life expectancy was in {min_life_expectancy_country_year_of_interest} with {min_life_expectancy_year_of_interest}')
    print('\n\u001b[34;1mHappiest Countries to Live in:')
    for country in happiest_countries:
        print(country)
