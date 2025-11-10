class Engine:
    def __init__(self,volume,hp, year):
        self.__hp = hp
        self.__year = year
        self.__volume = volume
        self.__is_working = False

    @property
    def is_working(self):
        return self.__is_working

    def __str__(self):
        return f"{self.__year},{self.__hp},{self.__volume}"
