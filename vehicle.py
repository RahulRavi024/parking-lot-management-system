class vehicle:
    def __init__(self, registration_number, color, vehicle_type):
        self.registration_number = registration_number
        self.color = color
        self.vehicle_type = vehicle_type
        
    def display_info(self):
        print(f"Registration Number: {self.registration_number}")
        print(f"Color: {self.color}")
        print(f"Vehicle Type: {self.vehicle_type}")