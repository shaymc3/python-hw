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

cat_1= Cat(3,"snopi","black")
cat_2= Cat(7,"mitzi","white" )

print(cat_1.name, cat_1.color)
print(cat_2.name, cat_2.color)