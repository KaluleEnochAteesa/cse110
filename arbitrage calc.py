# Function to calculate arbitrage
def calculate_arbitrage(num1, num2, num3, num4):
    numbers = [num1, num2, num3, num4]
    max_value = max(numbers)
    min_value = min(numbers)
    arbitrage = max_value - min_value
    return arbitrage

# Example usage
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))
num4 = float(input("Enter the fourth number: "))

arbitrage = calculate_arbitrage(num1, num2, num3, num4)
print(f"The arbitrage between the four numbers is: {arbitrage}")