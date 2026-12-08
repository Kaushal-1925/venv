
def priority_cleaning(rooms, priority, start):
    n = len(rooms)
    position = start

    while "dust" in rooms:
        best = -1

        for i in range(n):
            if rooms[i] == "dust":
                if best == -1:
                    best = i
                elif priority[i] < priority[best]:
                    best = i
                elif priority[i] == priority[best]:
                    if abs(position - i) < abs(position - best):
                        best = i

        print("Moving to room", best)
        print("Cleaning room", best)

        rooms[best] = "clean"
        position = best

    print("Final Status:", rooms)


n = int(input("Enter number of rooms: "))
rooms = []
priority = []

for i in range(n):
    rooms.append(input("Enter status (dust/clean): ").lower())
    priority.append(int(input("Enter priority (1=high): ")))

start = int(input("Enter starting room: "))

priority_cleaning(rooms, priority, start)
