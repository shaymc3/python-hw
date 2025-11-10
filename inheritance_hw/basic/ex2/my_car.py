from car import Car
from motorcycle import Motorcycle
from truck import Truck

my_car = Car(2000,5000,"Green",4)
my_truck = Truck(2025,200000,"White",5)
my_motorcycle = Motorcycle(1990,10000,"Black",False)


my_truck.truck_info()
my_car.car_info()
my_motorcycle.motorcycle_info()

print(repr(my_car))
print(my_motorcycle)
print(my_truck)

