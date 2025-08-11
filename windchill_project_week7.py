#i added a list to indicate dangerous temperatures in color red
#i also used a python idiom at the end of the code
def calculate_windchill(temp, speed):# function calculates windchill
    return 35.74 + 0.6215*temp - 35.75*(speed**0.16) + 0.4275*temp*(speed**0.16)#windchill formula

def convert_celsius_to_fahrenheit(temp):#function returns celsius to fahrenheit
    return temp * 9/5 + 32

def main():#main function of program
    temp = float(input("What is the temperature? "))#user enters temperature and it converted to float
    unit = input("Fahrenheit or Celsius (F/C)? ")#user specifies unit of temperature

    if unit.upper() == 'C':
        temp = convert_celsius_to_fahrenheit(temp)#convert celsius to fahrenheit

    dangerous_temperatures = []#store wind speeds and windchill for windchill less than -18
    for speed in range(5, 65, 5):#loop calculates and prints the wind chill for wind speeds from 5 to 60 mph
        windchill = calculate_windchill(temp, speed)# in increments of 5 mph using the calculate_windchill function
        print(f"At temperature {temp:.1f}F, and wind speed {speed} mph, the windchill is: {windchill:.2f}F")

        if windchill < -18:#wind chill is less than -18, it adds the wind speed and wind chill value to the 
            dangerous_temperatures.append((speed, windchill))#dangerous_temperatures list.

    if dangerous_temperatures:#wind chill values less than -18, this code prints them under the 
        print("\n\u001b[31mDangerous Temperatures:")#heading ‘Dangerous Temperatures’in red color
        for speed, windchill in dangerous_temperatures:
            print(f"At temperature {temp:.1f}F, and wind speed {speed} mph, the windchill is: {windchill:.2f}F")

if __name__ == "__main__":#This is a common Python idiom. If this file is being run directly (as opposed to being 
    main()#imported as a module), it calls the main function to start the program. If it’s being imported as a module
#, it allows the functions defined in the file to be used elsewhere without running the main function. This is useful for testing and reusing code.