import urllib.request

url = "https://byui-cse.github.io/cse110-ww-course/week06/life-expectancy.csv"
response = urllib.request.urlopen(url)
data = response.read().decode('utf-8').split('\n')

lowest = float('inf')
highest = float('-inf')

for line in data[1:]:  # Skip the header
    parts = line.split(',')
    if len(parts) > 2:  # Ensure there are enough parts
        try:
            life_expectancy = float(parts[2])
            lowest = min(lowest, life_expectancy)
            highest = max(highest, life_expectancy)
        except ValueError:
            pass  # Ignore lines with invalid data

print(f"Lowest Life Expectancy: {lowest}")
print(f"Highest Life Expectancy: {highest}")
