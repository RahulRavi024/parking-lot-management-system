class ParkingSpot:
    def __init__(self, spot_number):
        self.spot_number = spot_number
        self.is_occupied = False
        self.vehicle = None

    def park_vehicle(self, vehicle):
        self.vehicle = vehicle
        self.is_occupied = True

    def remove_vehicle(self):
        self.vehicle = None
        self.is_occupied = False