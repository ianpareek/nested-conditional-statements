print("=============")
print("Welcome to Ride builder!")
print("=============")

print("Step 1: Pick your vehicle")
print("1. Bike")
print("2. Car")
print()

choice = int(input("Enter your choice- 1 or 2:"))

if choice == 1:
    print("Step 2: Pick your bike")
    print("1. Scooty")
    print("2. Mountain Bike")
    print()
    bike_choice = int(input("Enter your choice- 1 or 2:"))
    if bike_choice == 1:
        print("You picked: Scooty")
        print("Top speed: 80 km/h")
        print("Best for: city roads")
    elif bike_choice == 2:
        print("You picked: Mountain Bike")
        print("Top speed: 40 km/h")
        print("Best for: off-road trails")
    else:
        print("Invalid choice.")
        print("Please choose 1 or 2.")
elif choice == 2:
    print("Step 2: Pick your car")
    print("1. Sedan")
    print("2. SUV")
    print()

    car_choice = int(input("Enter your choice- 1 or 2:"))
    if car_choice == 1:
        print("You picked: Sedan")
        print("Seats: 5")
        print("Best for: family trips")
    elif car_choice == 2:
        print("You picked: SUV")
        print("Seats: 7")
        print("Best for: off-road adventures")
else:
    print("Invalid choice.")
    print("Please choose 1 or 2.")

print("Your custom ride is ready, enjoy your journey!")
