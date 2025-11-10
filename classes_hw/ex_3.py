class Rectangle:
    def __init__(self,area,color):
        self.__area = area
        self.__color = color

    @property
    def color(self):
        return self.__color

    @color.setter
    def color(self, value):
        self.__color = value

    @property
    def area(self):
        return self.__area

    @area.setter
    def area(self, value):
        self.__area = value




class Circle:
    def __init__(self,area,color):
        self.__area = area
        self.__color = color

    @property
    def color(self):
        return self.__color

    @color.setter
    def color(self, value):
        self.__color = value

    @property
    def area(self):
        return self.__area

    @area.setter
    def area(self, value):
        self.__area = value


circle = Circle(200,"blue")
rectangle = Rectangle(300,"red")

print(f'Rectangle: {rectangle.color},{rectangle.area}')
print(f'Circle: {circle.color},{circle.area}')
