class Stations:

    def __init__(self,stations: list):
        self.__stations = stations
        self.__current_station = self.__stations[0]

    @property
    def current_station(self):
        return self.__current_station

    def change_station(self) -> None:
        next_station = self.__stations.index(self.__current_station) + 1

        if next_station >= len(self.__stations):
            self.__current_station = self.__stations[0]
        else:
            self.__current_station = self.__stations[next_station]







