
def goal_based(rooms, start):
    n = len(rooms)
    position = start

    while "dust" in rooms:
        if rooms[position] == "dust":
            print("Cleaning room", position)
            rooms[position] = "clean"
        else:
            print("Room", position, "is already clean")

        position = (position + 1) % n

    print("Goal Achieved!")
    print("All rooms are clean:", rooms)


n = int(input("Enter number of rooms: "))
rooms = []

for i in range(n):
    rooms.append(input("Enter status (dust/clean): ").lower())

start = int(input("Enter starting room: "))

goal_based(rooms, start)
