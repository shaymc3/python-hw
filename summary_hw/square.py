from shape import Shapes


class Square(Shapes):

    def __init__(self, width, color,name):
        super().__init__(name,color)
        self.__width = width


    def get_area(self):
        return self.__width*self.__width

    def get_circumference(self):
        return self.__width*4

    def get_info(self):
        return f"{self.name}: Width = {self.__width} Color = {self.color}"