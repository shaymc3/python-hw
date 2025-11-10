from ex.disk import Disk

class Computer:
    def __init__(self, manufacture, color, price, discs):
        self.__manufacture = manufacture
        self.__color = color
        self.__price = price
        self.__discs = list(discs)

    @property
    def discs(self):
        return self.__discs

    def __str__(self):

        return f"{self.__manufacture}, {self.__color}, {self.__price}, {self.discs}"

