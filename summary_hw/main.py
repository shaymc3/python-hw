from circle import Circle
from rectangle import Rectangle
from right_triangle import RightTringle
from shape import Shapes
from square import Square

RUN: bool = True
SHAPE_LIST: list[Shapes] = []
USER_NAME: str = ""

def main_menu():
    user_input = 0
    try:
        user_input = int(input(f"""
Welcome {USER_NAME}!
What do you want to do?

1. Add new shape
2. List all shapes
3. Sum all circumferences
4. Sum all areas
5. Find biggest circumference
6. Find biggest area
7. Exit
"""))
        match user_input:
            case 1:
                shapes_menu()
            case 2:
                list_all_shapes()
            case 3:
                get_all_circumference()
            case 4:
                get_all_area()
            case 5:
                get_biggest_circumference()
            case 6:
                get_biggest_area()
            case 7:
                exit_app()
            case _:
                print("Invalid")
                go_back()

    except ValueError:
        print("Invalid")
        go_back()

def shapes_menu():
    user_input = 0
    try:
        user_input = int(input(
"""
Choose shape:
1. Square
2. Rectangle
3. Circle
4. Right triangle
"""))
        match user_input:
            case 1:
                square()
            case 2:
                rectangle()
            case 3:
                circle()
            case 4:
                right_tringle()
            case _:
                print("Invalid")
                go_back()

    except ValueError:
        print("Invalid")
        go_back()


def color_list_menu():
    user_input = 0
    try:
        user_input = int(input("""
Choose color:
1. White
2. Blue
3. Green
4. Yellow
5. Red
"""))
        match user_input:
            case 1:
                return "White"
            case 2:
                return "Blue"
            case 3:
                return "Green"
            case 4:
                return "Yellow"
            case 5:
                return "Red"
            case _:
                print("invalid")
                go_back()

    except ValueError:
        print("Invalid")
        go_back()
        
def square() -> None:

    name = set_name("Square")

    width = add_width()
    if width is not None:
        color = color_list_menu()
        if color is not None:
            new_square = Square(width,color,name)
            add_shape_to_list(new_square,name)

def rectangle():

    name = set_name("Rectangle")
    height = add_height()
    if height is not None:
        width = add_width()
        if width is not None:
            color = color_list_menu()
            if color is not None:
                new_rectangle = Rectangle(width,height, color, name)
                add_shape_to_list(new_rectangle,name)

def circle():

    name = set_name("Circle")
    radius = add_radius()
    if radius is not None:
        color = color_list_menu()
        if color is not None:
            new_circle = Circle(radius, color, name)
            add_shape_to_list(new_circle,name)

def right_tringle():

    name = set_name("Right_tringle")
    width = add_width()
    if width is not None:
        height = add_height()
        if height is not None:
            color = color_list_menu()
            if color is not None:
                new_right_tringle = RightTringle(width,height, color, name)
                add_shape_to_list(new_right_tringle,name)


def get_valid_dimension(dim):
    try:
        user_input = int(input(f"Enter {dim}: "))
        if not (1 <= user_input <= 10000):
            print("Please enter a number between 1 - 10000.")
            go_back()
        else:
            return user_input

    except ValueError:
        print("invalid")
        go_back()


def add_radius():
    return get_valid_dimension("Radius")

def add_width():
    return get_valid_dimension("Width")

def add_height():
    return get_valid_dimension("Height")

def list_all_shapes():
    if check_if_shape_exist():

        print("Your shapes:\n")
        for shape in SHAPE_LIST:
            print(f"{shape.get_info()}")

    go_back()

def get_all_circumference():
    if check_if_shape_exist():

        total = 0
        for shape in SHAPE_LIST:
            print(f"{shape.name} circumferences: {shape.get_circumference()}")
            total += shape.get_circumference()
        print(f"\nthe total circumference of all the shapes: {total}")

    go_back()

def get_all_area():
    if check_if_shape_exist():

        total = 0
        for shape in SHAPE_LIST:
            print(f"{shape.name} area: {shape.get_area()}")
            total += shape.get_area()
        print(f"\nthe total area of all the shapes: {total}")

    go_back()

def get_biggest_circumference():
    if check_if_shape_exist():

        name = ""
        biggest = 0
        for shape in SHAPE_LIST:
            if biggest < shape.get_circumference():
                biggest = shape.get_circumference()
                name = shape.name
        print(f"Shape {name} has the largest circumference: {biggest}\n")

    go_back()

def get_biggest_area():
    if  check_if_shape_exist():

        name = ""
        biggest = 0
        for shape in SHAPE_LIST:
            if biggest < shape.get_area():
                biggest = shape.get_area()
                name = shape.name
        print(f"Shape {name} has the largest area: {biggest}\n")

    go_back()


def add_shape_to_list(shape:Shapes,name):
    SHAPE_LIST.append(shape)
    print(f"{name} Shape is added!\n")
    go_back()

def set_name(name):
    n = len(SHAPE_LIST) + 1
    new_name = f"{name}_{n}"
    return new_name

def check_if_shape_exist():
    if len(SHAPE_LIST) == 0:
        print("You dont have any shape")
        return False
    return True

def go_back():
    input("\nPress any key to go back...")
    return None

def exit_app():
    global RUN
    RUN = False
    print(f"Goodbye {USER_NAME}!")


if __name__ == '__main__':
    while RUN:
        USER_NAME = USER_NAME or input("What is your name? ")
        main_menu()
