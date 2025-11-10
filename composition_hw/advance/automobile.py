from wheels import Wheels


class Automobile:
    def __init__(self,firm,model,year,radio,wheels: list[Wheels]):
        self.__wheels = wheels
        self.__firm = firm
        self.__model = model
        self.__year = year
        self.__radio = radio

    def __str__(self):
        return f"Car: {self.__firm}, Model: {self.__model}, Year: {self.__year}"

    def radio_turn_on(self):
        self.__radio.turn_on()

    def radio_turn_off(self):
        self.__radio.turn_off()

    def change_station(self):
        self.__radio.change_station()

    def get_radio_station(self):
        self.__radio.get_station()

    def get_radio_state(self):
        self.__radio.get_state()

    def get_air_pressure(self):
        for i,wheel in enumerate(self.__wheels):
            if i == 0:
                i = "Reserve"
            print(f"air in wheel {i}: {wheel.get_air_pressure()}")

    def puncher(self,wheel):
        if self.__wheels[0].air_pressure == 0:
            print("oh no, you dont have air pressure in the reserve wheel")
        else:
            self.__wheels[wheel].air_pressure = 0
            print(f"you have puncher on wheel {wheel}, pressure: {self.__wheels[wheel].get_air_pressure()}")
            print("repacing the wheel.. ")
            self.__wheels[wheel].air_pressure = self.__wheels[0].air_pressure
            self.__wheels[0].air_pressure = 0
            print("done! ")


        