from vehicle import Vehicle


class Motorcycle(Vehicle):

    def __init__(self, year, price, color, has_side_car):
        super().__init__(year, price, color)
        self.__has_side_car = has_side_car

    def motorcycle_info(self):
        self.print_info()
        print(f"has side car: {self.__has_side_car}")

    def __repr__(self):
        return f"{self.__has_side_car=}"