from enum import Enum

class TransportMode(Enum):
    WALKING="walking"
    BIKE="bike"
    TRAIN="train"

class TransportService:
    def __init__(self, transport_mode: TransportMode):
        self.__transport_mode: TransportMode = transport_mode

    def set_mode(self, new_transport_mode: TransportMode):
        self.__transport_mode: TransportMode = new_transport_mode

    def eta(self):
        if self.__transport_mode== TransportMode.WALKING:
            print("Walking will take 15 mins")
        elif self.__transport_mode == TransportMode.BIKE:
            print("Bike will take 10 mins")
        elif self.__transport_mode == TransportMode.TRAIN:
            print("Train will take 5 mins")

    def directions(self):
        if self.__transport_mode == TransportMode.WALKING:
            print("Go straight and take left")
        elif self.__transport_mode == TransportMode.BIKE:
            print("Go to flyover")
        elif self.__transport_mode == TransportMode.TRAIN:
            print("Just sit in your coach")