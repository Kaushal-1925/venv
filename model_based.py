
def model_based(rooms, start):
    n = len(rooms)
    position = start

    visited = set()
    internal_state = {}

    while len(visited) < n:
        status = rooms[position]

        internal_state[position] = status
        visited.add(position)

        print("Perceived Room:", position)

        if status == "dust":
            print("Cleaning room", position)
            rooms[position] = "clean"
            internal_state[position] = "clean"
        else:
            print("Room", position, "is already clean")

        for i in range(1, n + 1):
            next_pos = (position + i) % n

            if next_pos not in visited:
                position = next_pos
                break

    print("Internal State:", internal_state)
    print("Final Status:", rooms)


n = int(input("Enter number of rooms: "))
rooms = []

for i in range(n):
    rooms.append(input("Enter status (dust/clean): ").lower())

start = int(input("Enter starting room: "))

model_based(rooms, start)
