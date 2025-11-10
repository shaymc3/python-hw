from vehicle import Vehicle


class Car(Vehicle):
    def __init__(self,year, price, color,number_of_doors):
        super().__init__(year, price, color)
        self.__number_of_doors = number_of_doors

    def car_info(self):
        self.print_info()
        print(f"number of doors: {self.__number_of_doors}")


    def __repr__(self):
        return f"{self.__number_of_doors=}"