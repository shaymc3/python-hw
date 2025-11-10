class Cat:

    def __init__(self,age,name,color):
        self.__age = age
        self.__name = name
        self.__color = color


    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        self.__age = value

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        self.__name = value

    @property
    def color(self):
        return self.__color

    @color.setter
    def color(self, value):
        self.__color = value

cats = [
Cat(3, "luna", "black"),
Cat(5, "tiger", "orange"),
Cat(2, "snow", "gray"),
Cat(9, "bella", "brown"),
Cat(4, "milo", "white")
]

for cat in cats:
    print(cat.name,cat.color)