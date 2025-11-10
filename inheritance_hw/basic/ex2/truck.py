from vehicle import Vehicle

class Truck(Vehicle):
    def __init__(self, year, price, color, number_of_axles):
        super().__init__(year, price, color)
        self.__number_of_axles = number_of_axles

    def truck_info(self):
        self.print_info()
        print(f"number of axles: {self.__number_of_axles}")

    def __repr__(self):
        return f"{self.__number_of_axles=}"
