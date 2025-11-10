from abc import abstractmethod, ABC


class Shapes(ABC):
    def __init__(self,name,color):
        self.__color = color
        self.__name = name

    @property
    def name(self):
        return self.__name

    @property
    def color(self):
        return self.__color

    @abstractmethod
    def get_area(self) -> int:
        pass

    @abstractmethod
    def get_info(self) -> str:
        pass

    @abstractmethod
    def get_circumference(self) -> int:
        pass
