
def battery_cleaning(rooms, battery, start):
    position = start
    n = len(rooms)

    while True:
        if rooms[position] == "dust":
            if battery >= 2 + position:
                print("Cleaning room", position)
                rooms[position] = "clean"
                battery -= 2
                print("Battery left:", battery)
            else:
                print("Battery low! Returning to charger.")
                battery -= position
                position = 0
                print("Reached charging point.")
                break

        if position == n - 1:
            break

        if battery < position + 2:
            print("Battery low! Returning to charger.")
            battery -= position
            position = 0
            print("Reached charging point.")
            break

        position += 1
        battery -= 1
        print("Moving to room", position)

    print("Final Status:", rooms)
    print("Remaining Battery:", battery)


n = int(input("Enter number of rooms: "))
rooms = []

for i in range(n):
    rooms.append(input("Enter status (dust/clean): ").lower())

battery = int(input("Enter battery power: "))
start = int(input("Enter starting room: "))

battery_cleaning(rooms, battery, start)
