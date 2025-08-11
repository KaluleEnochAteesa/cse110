
def calculate_windchill(temp, speed):# fu
    return 35.74 + 0.6215*temp - 35.75*(speed**0.16) + 0.4275*temp*(speed**0.16)#windchill formula

def main():
    temp = float(input("What is the temperature? "))
    unit = input("Fahrenheit or Celsius (F/C)? ")
    
    if unit.upper() == 'C':
        temp = temp * 9/5 + 32  # Convert to Fahrenheit for calculation

    for speed in range(5, 65, 5):
        windchill = calculate_windchill(temp, speed)
        print(f"At temperature {temp:.1f}F, and wind speed {speed} mph, the windchill is: {windchill:.2f}F")

if __name__ == "__main__":
    main()
