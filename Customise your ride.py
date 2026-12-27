print("Welcome to my app. Select you ride:")
print("1. Bike")
print("2. Car")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("Selct you bike: ")
    print("1. Scooty")
    print("2. Scooter")

    bike = int(input("Enter your choice: "))

    if bike == 1:
        print("You selected Scooty")
    else:
        print("You selected scooter")

elif choice == 2:
    print("Select your car: ")
    print("1. Sedan")
    print("2. SUV")

    car = int(input("Enter your choice: "))
    if car == 1:
        print("You selected Sedan")
    else:
        print("You selected SUV")

else:
    print("Invalid choice!")
    

