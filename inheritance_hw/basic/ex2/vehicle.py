class Vehicle:

    def __init__(self, year, price, color):
        self.__color = color
        self.__price = price
        self.__year = year

    def print_info(self):
        print(f"year: {self.__year}, color: {self.__color}, price: {self.__price}")

    def __repr__(self):
        return f"{self.__year=}, {self.__price=}, {self.__color=}"