from beard import Beard
from legs import Legs
from tail import Tail

class Goat:

    def __init__(self,beard: Beard, legs: Legs, tail: Tail, age,weight):
        self.__beard = beard
        self.__legs = legs
        self.__tail = tail
        self.__age = age
        self.__weight = weight






    def __str__(self):
        return f"The goat is {self.__age} years old\nHis beard color: {self.__beard.color}\nHis weight: {self.__weight}\nHe have {len(self.__legs.legs)} legs \nand also have a small {self.__tail.length} MM tail\n"



