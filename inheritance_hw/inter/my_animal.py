class Animal:
    def __init__(self,legs):
        self.__legs = legs

    @staticmethod
    def how_do_you_live():
        print("I breath oxygen\n")

    def how_many_legs(self):
        print(f"this question is too general")

##################################################################
class Reptile(Animal):
    def __init__(self,legs = 0):
        super().__init__(legs)
        self.__legs = legs

    def how_many_legs(self):
        print(f"I have {self.__legs} legs")

##################################################################
class Mammal(Animal):
    def __init__(self, legs):
        super().__init__(legs)
        self.__legs = legs

    def how_many_legs(self):
        print(f"I have {self.__legs} legs")

##################################################################
class Monkey(Mammal):
    def __init__(self,legs):
        super().__init__(legs)

##################################################################
class Cat(Mammal):
    def __init__(self,legs):
        super().__init__(legs)

##################################################################
class Gorilla(Monkey):
    def __init__(self,legs):
        super().__init__(legs)

    def info(self):
        print("I am Gorilla")
        self.how_many_legs()
        self.how_do_you_live()

##################################################################
class Lizard(Reptile):
    def __init__(self,legs):
        super().__init__(legs)

##################################################################
class Snake(Reptile):
    def __init__(self):
        super().__init__()


    def how_many_legs(self):
        print("Snakes dont have legs")

##################################################################
class Anaconda(Snake):
    def __init__(self):
        super().__init__()


    def info(self):
        print("I am Anaconda")
        self.how_many_legs()
        self.how_do_you_live()

##################################################################
class Chameleon(Lizard):
    def __init__(self, legs):
        super().__init__(legs)

    def info(self):
        print("I am Chameleon")
        self.how_many_legs()
        self.how_do_you_live()


gorilla = Gorilla(2)
gorilla.info()

anaconda = Anaconda()
anaconda.info()

chameleon = Chameleon(4)
chameleon.info()