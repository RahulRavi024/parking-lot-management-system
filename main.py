from vehicle import Vehicle
from parking_lot import ParkingLot

parking = ParkingLot(6)

while True:
    print("Welcome to the Parking Lot Management System!!!")
    print("Please select an option:")
    print("1.Display parking lot status")
    print("2. Park a vehicle")
    print("3. Remove a vehicle")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        parking.display_info()

    elif choice == '2':
        registration_number = input("Enter vehicle registration number: ")
        color = input("Enter vehicle color: ")
        vehicle_type = input("Enter vehicle type (Car/Bike/Truck): ")
        vehicle = Vehicle(registration_number, color, vehicle_type)
        parking.park_vehicle(vehicle)

    elif choice == '3':
        registration = input("Enter vehicle registration number: ")
        parking.remove_vehicle(registration)

    elif choice == '4':
        print("Exiting the Parking Lot Management System. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")

    
