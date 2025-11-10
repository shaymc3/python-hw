import math

class Rectangle:
    def __init__(self,color,height,width):

        self.__color = color
        self.__width = width
        self.__height = height


    @property
    def color(self):
        return self.__color

    @color.setter
    def color(self, value):
        self.__color = value

    @property
    def width(self):
        return self.__width

    @width.setter
    def width(self, value):
        self.__width = value

    @property
    def height(self):
        return self.__height

    @height.setter
    def height(self, value):
        self.__height = value

    def calc_area(self):
        area = self.__width * self.__height
        return area


class Circle:
    def __init__(self,color,radius):
        self.__radius = radius
        self.__color = color

    @property
    def color(self):
        return self.__color

    @color.setter
    def color(self, value):
        self.__color = value

    @property
    def radius(self):
        return self.__radius

    @radius.setter
    def radius(self, value):
        self.__radius = value

    def calc_area(self):
        area = (self.__radius**2) * math.pi
        return area

circle = Circle('White',5)
rectangle = Rectangle('Blue',5,20)
print(f'Circle: {circle.calc_area()} {circle.color}')
print(f'Rectangle: {rectangle.calc_area()} {rectangle.color}')

circle.radius = 23
print(f'Circle: {circle.calc_area()} {circle.color}')

