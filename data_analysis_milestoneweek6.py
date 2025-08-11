
# Open the file
with open('life-expectancy.csv', 'r') as file:
    # Skip the header of the file
    next(file)

    # Initialize min and max life expectancy
    min_life_expectancy = float('inf')
    max_life_expectancy = float('-inf')

    # Iterate through each line in the file
    for line in file:
        # Split the line into parts
        parts = line.split(',')

        # Get the life expectancy
        life_expectancy = float(parts[3])

        # Update min and max life expectancy
        min_life_expectancy = min(min_life_expectancy, life_expectancy)
        max_life_expectancy = max(max_life_expectancy, life_expectancy)

# Print the lowest and highest life expectancy
print(f'Lowest Life Expectancy: {min_life_expectancy}')
print(f'Highest Life Expectancy: {max_life_expectancy}')
