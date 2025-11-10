from advance.wheels import Wheels
from automobile import Automobile
from radio import Radio
from stations import Stations


fm_station = Stations(
    [(91.8,"Galgalatz"),(95.5,"Kan Bet"),(99.0,"Eco 99FM"),(100.0,"Radius 100FM"),(103.0,"Radio 103FM")])

fm_radio = Radio(fm_station)

wheels = [Wheels("BBS",36),Wheels("BBS",36),Wheels("BBS",36),Wheels("BBS",36),Wheels("BBS",36),]

my_car = Automobile("Toyota","Corola",2005,fm_radio,wheels)

print(my_car)
print("\nturn on the radio = 1 \nturn off the radio = 2 \nget radio state = 3 \nget radio station = 4 \nchange station = 5 \nget air pressure = 6\nget puncher on wheel 2 = 7\n")
while True:
    user_input = int(input("\nwhat do you want?\n"))

    if user_input == 1:
        my_car.radio_turn_on()
    elif user_input == 2:
        my_car.radio_turn_off()
    elif user_input == 3:
        my_car.get_radio_state()
    elif user_input == 4:
        my_car.get_radio_station()
    elif user_input == 5:
        my_car.change_station()
    elif user_input == 6:
        my_car.get_air_pressure()
    elif user_input == 7:
        my_car.puncher(2)
    else:
        print("invalid")