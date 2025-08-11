def calculate_windchill(temp, speed):
    # Calculate and return the wind chill based on a given temperature and wind speed
    return 35.74 + 0.6215*temp - 35.75*(speed**0.16) + 0.4275*temp*(speed**0.16)

def convert_celsius_to_fahrenheit(temp):
    # Convert from Celsius to Fahrenheit and return the converted temperature
    return temp * 9/5 + 32

def main():
    temp = float(input("What is the temperature? "))
    unit = input("Fahrenheit or Celsius (F/C)? ")

    # If the temperature is in Celsius, convert it to Fahrenheit
    if unit.upper() == 'C':
        temp = convert_celsius_to_fahrenheit(temp)

    # Loop through wind speeds from 5 to 60 mph, incrementing by 5
    for speed in range(5, 65, 5):
        # Calculate the wind chill for each wind speed
        windchill = calculate_windchill(temp, speed)
        # Display the wind chill value to 2 decimals of precision
        print(f"At temperature {temp:.1f}F, and wind speed {speed} mph, the windchill is: {windchill:.2f}F")

if __name__ == "__main__":
    main()

