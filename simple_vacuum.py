
def vacuum_agent(rooms, start):
    position = start

    print("\nInitial Room Status:", rooms)
    print("Starting Position:", position)

    for i in range(len(rooms)):
        if rooms[position] == "dust":
            print("Room", position, "is dirty. Cleaning...")
            rooms[position] = "clean"
            print("Room", position, "cleaned.")
        else:
            print("Room", position, "is already clean.")

        if position < len(rooms) - 1:
            position += 1
        else:
            break

    print("\nFinal Room Status:", rooms)
    print("All rooms cleaned!")


n = int(input("Enter number of rooms: "))

rooms = []

for i in range(n):
    status = input("Enter status (dust/clean): ").lower()
    rooms.append(status)

start = int(input("Enter starting room (0 to n-1): "))

vacuum_agent(rooms, start)
