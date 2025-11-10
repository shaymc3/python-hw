from engine import Engine

class Car:

    def __init__(self, manufacture, year, color, price, engine):
        self.__engine = engine
        self.__price = price
        self.__color = color
        self.__year = year
        self.__manufacture = manufacture

    def __str__(self):
        return f"Car Details: {self.__manufacture=} {self.__color=} {self.__price=} {self.__year=} {self.__engine}"

    @property
    def price(self):
        return self.__color

    @price.setter
    def price(self, value):
        discount = self.__price * 100 / value
        self.__price = discount

    def start(self):
        self.__engine.__is_working = True

    def stop(self):
        self.__engine.__is_working = False

    @property
    def engine(self):
        return self.__engine

###########################################################################


engine1 = Engine(2500,350,2025)

hyundai = Car("Hyundai",2025,"Black",100000,engine1)

hyundai.start()
print(hyundai.engine.is_working)


