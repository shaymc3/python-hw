class Disk:
    def __init__(self,capacity,used_capacity,price):
        self.__price = price
        self.__used_capacity = used_capacity
        self.__capacity = capacity

    @property
    def used_capacity(self):
        return self.used_capacity

    @used_capacity.setter
    def used_capacity(self,value):
        self.__used_capacity = value

    def free_space(self):
        return self.__capacity - self.__used_capacity

    def __str__(self):
        return f"Disc: {self.__price}, {self.__capacity}, {self.__used_capacity}"