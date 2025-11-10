class Beard:

    def __init__(self, color):
        self.__color = color

    @property
    def color(self):
        return self.__color
