
def wumpus_world():

    world = [
        ["S", " ", "P", " "],
        [" ", "W", " ", "P"],
        [" ", " ", " ", " "],
        ["P", " ", "G", " "]
    ]

    position = (0, 0)
    visited = set()
    safe = {(0, 0)}
    path = []

    while True:

        r, c = position
        visited.add(position)
        path.append(position)

        print("\nAgent Position:", position)

        if world[r][c] == "G":
            print("Gold Found!")
            print("Final Result: SUCCESS")
            break

        # Check surrounding boxes
        neighbours = [
            (r-1, c), (r+1, c),
            (r, c-1), (r, c+1)
        ]

        breeze = False
        stench = False

        for nr, nc in neighbours:
            if 0 <= nr < 4 and 0 <= nc < 4:
                if world[nr][nc] == "P":
                    breeze = True
                if world[nr][nc] == "W":
                    stench = True

        # Learn from percepts
        if breeze:
            print("Breeze detected! Avoiding surrounding boxes.")
        if stench:
            print("Stench detected! Avoiding surrounding boxes.")

        if not breeze and not stench:
            print("No Breeze or Stench. Surrounding boxes are safe.")

            for cell in neighbours:
                nr, nc = cell
                if 0 <= nr < 4 and 0 <= nc < 4:
                    safe.add(cell)

        # Choose another safe path
        found = False

        for cell in neighbours:
            if cell in safe and cell not in visited:
                position = cell
                found = True
                break

        if not found:
            print("No safe path available!")
            print("Final Result: FAILURE")
            break

    print("\nFinal Agent Path:")
    print(path)


wumpus_world()
