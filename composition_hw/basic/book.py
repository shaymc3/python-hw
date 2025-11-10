from author import Author
class Book:

    def __init__(self,name,price,author: Author):
        self.__name = name
        self.__price = price
        self.__author = author

    def __str__(self):
        return f"Book name: {self.__name}\nPrice: {self.__price}\n{self.__author}"

    def who_is_the_author(self):
        return self.__author.name