class Wheels:
    def __init__(self,brand,air_pressure):

        self.__brand = brand
        self.__air_pressure = air_pressure

    def get_air_pressure(self):
        return self.__air_pressure

    @property
    def air_pressure(self):
        return self.__air_pressure

    @air_pressure.setter
    def air_pressure(self, value):
        self.__air_pressure = value
