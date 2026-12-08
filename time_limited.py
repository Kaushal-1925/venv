
def time_cleaning(rooms, start, total_time, move_time, clean_time):
    position = start
    n = len(rooms)

    while "dust" in rooms:
        best = -1

        for i in range(n):
            if rooms[i] == "dust":
                if best == -1 or abs(position - i) < abs(position - best):
                    best = i

        distance = abs(position - best)
        required = distance * move_time + clean_time

        if required > total_time:
            print("Not enough time to clean another room.")
            break

        print("Moving to room", best)
        total_time -= distance * move_time

        print("Cleaning room", best)
        rooms[best] = "clean"
        total_time -= clean_time

        position = best
        print("Remaining time:", total_time)

    print("Final Status:", rooms)
    print("Time Left:", total_time)


n = int(input("Enter number of rooms: "))
rooms = []

for i in range(n):
    rooms.append(input("Enter status (dust/clean): ").lower())

start = int(input("Enter starting room: "))
total_time = int(input("Enter total available time: "))
move_time = int(input("Enter movement time: "))
clean_time = int(input("Enter cleaning time: "))

time_cleaning(rooms, start, total_time, move_time, clean_time)
