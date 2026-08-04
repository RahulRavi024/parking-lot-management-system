from parking_spot import ParkingSpot

class ParkingLot:
    def __init__(self, total_spots):
        self.spots =[]
        for i in range(1, total_spots + 1):
            self.spots.append(ParkingSpot(i))

    def park_vehicle(self,vehicle):
        for spot in self.spots:
            if not spot.is_occupied:
                spot.park_vehicle(vehicle)
                print(f"Vehicle with registration number {vehicle.registration_number} parked at spot {spot.spot_number}.")
                return
        print("Parking lot is full. Cannot park the vehicle.")

    def remove_vehicle(self, registration_number):
        for spot in self.spots:
            if spot.is_occupied and spot.vehicle.registration_number == registration_number:
                spot.remove_vehicle()
                print(f"Vehicle with registration number {registration_number} removed from spot {spot.spot_number}.")
                return
        print(f"No vehicle with registration number {registration_number} found in the parking lot.")