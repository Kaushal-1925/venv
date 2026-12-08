
def utility_based(rooms, start):
    n = len(rooms)
    position = start
    visited = set()

    while len(visited) < n:
        if rooms[position] == "dust":
            clean_utility = 10
            move_utility = 5

            if clean_utility > move_utility:
                print("Utility 10: Cleaning room", position)
                rooms[position] = "clean"

        else:
            print("Utility 0: Room", position, "is clean")

        visited.add(position)

        for i in range(1, n + 1):
            next_pos = (position + i) % n

            if next_pos not in visited:
                position = next_pos
                break

    print("Final Status:", rooms)


n = int(input("Enter number of rooms: "))
rooms = []

for i in range(n):
    rooms.append(input("Enter status (dust/clean): ").lower())

start = int(input("Enter starting room: "))

utility_based(rooms, start)
