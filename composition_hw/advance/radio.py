class Radio:

    def __init__(self,stations):
        self.__is_on = False
        self.__stations = stations

    def get_state(self):
        if self.__is_on:
            print("Radio is ON")
        else:
            print("Radio is OFF")

    def get_station(self):
        if self.__is_on:
            print(f"Current station: {self.__stations.current_station}")
        else:
            print("Radio is OFF")

    def change_station(self):
        if self.__is_on:
            self.__stations.change_station()
            print(f"station is changed to: {self.__stations.current_station}")
        else:
            print("Radio is OFF")

    def turn_on(self):
        if self.__is_on:
            print("Radio is already ON")
        else:
            self.__is_on = True
            print("Radio is turned ON")

    def turn_off(self):
        if not self.__is_on:
            print("Radio is already OFF")
        else:
            self.__is_on = False
            print("Radio turned OFF")

