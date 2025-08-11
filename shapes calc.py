def compute_area_square(side):
    return compute_area_rectangle(side, side)

def compute_area_rectangle(length, width):
    return length * width

def compute_area_circle(radius):
    return 3.14159 * radius * radius

while True:
    shape = input("What kind of shape do you have? (Enter 'quit' to exit) ")
    if shape.lower() == "quit":
        break
    elif shape.lower() == "square":
        side = float(input("What is the length of a side of the square? "))
        area = compute_area_square(side)
        print(f"The area of the square is: {area}")
    elif shape.lower() == "rectangle":
        length = float(input("What is the length of the rectangle? "))
        width = float(input("What is the width of the rectangle? "))
        area = compute_area_rectangle(length, width)
        print(f"The area of the rectangle is: {area}")
    elif shape.lower() == "circle":
        radius = float(input("What is the radius of the circle? "))
        area = compute_area_circle(radius)
        print(f"The area of the circle is: {area}")
    else:
        print("Invalid shape. Please enter 'square', 'rectangle', or 'circle'.")
