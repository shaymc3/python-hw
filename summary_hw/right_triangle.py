from shape import Shapes
import math

class RightTringle(Shapes):

    def __init__(self, width,height,color,name):
        super().__init__(name,color)
        self.__height = height
        self.__width = width

    def get_circumference(self):
        return  self.__width + self.__height + math.sqrt(self.__width*self.__width + self.__height*self.__height)


    def get_info(self):
        return f"{self.name}: Width = {self.__width} Height = {self.__height} Color = {self.color}"

    def get_area(self):
        return (self.__width * self.__height) / 2
