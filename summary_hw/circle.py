import math

from shape import Shapes


class Circle(Shapes):

    def __init__(self, radius,color,name):
        super().__init__(name,color)
        self.__radius = radius


    def get_circumference(self):
        return self.__radius * math.pi * 2

    def get_info(self):
        return f"{self.name}: Radius = {self.__radius} Color = {self.color}"

    def get_area(self):
        return self.__radius * self.__radius * math.pi