
def battery_cleaning(rooms, battery, start):
    position = start
    n = len(rooms)
    max_battery = battery

    while "d" in rooms:

        if rooms[position] == "d":
            if battery >= 2:
                print("Cleaning room", position)
                rooms[position] = "c"
                battery -= 2
                print("Battery left:", battery)

        if "d" not in rooms:
            break

        next_position = (position + 1) % n

        # Check battery needed to clean and return to charger
        distance = abs(position - 0)

        if battery < 1 + 2 + (position + 1):
            print("Battery low! Returning to charger.")
            battery -= distance
            position = 0
            print("Reached charging point.")

            battery = max_battery
            print("Battery recharged:", battery)

        else:
            battery -= 1
            position = next_position
            print("Moving to room", position)

    print("\nAll rooms cleaned!")
    print("Final Status:", rooms)
    print("Remaining Battery:", battery)


n = int(input("Enter number of rooms: "))
rooms = []

for i in range(n):
    rooms.append(input("Enter status (d/c): ").lower())

battery = int(input("Enter battery power: "))
start = int(input("Enter starting room: "))

battery_cleaning(rooms, battery, start)
