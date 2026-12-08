
def neighbours(r, c):
    cells = [(r-1,c), (r+1,c), (r,c-1), (r,c+1)]
    return [(x,y) for x,y in cells if 0 <= x < 4 and 0 <= y < 4]


def wumpus_world():

    world = [
        ["S", " ", "P", " "],
        [" ", "W", " ", "P"],
        [" ", " ", " ", " "],
        ["P", " ", "G", " "]
    ]

    visited = set()
    safe = {(0,0)}
    stench_cells = []
    breeze_cells = []
    possible_wumpus = set()
    possible_pits = set()

    stack = [(0,0)]
    path = []

    while stack:

        r,c = stack[-1]

        if (r,c) not in visited:

            visited.add((r,c))
            path.append((r,c))

            print("\nAgent Position:", (r,c))

            if world[r][c] == "G":
                print("Gold Found!")
                print("SUCCESS")
                break

            cells = neighbours(r,c)

            breeze = any(world[x][y] == "P" for x,y in cells)
            stench = any(world[x][y] == "W" for x,y in cells)

            if breeze:
                print("Breeze detected!")
                breeze_cells.append((r,c))
            else:
                print("No Breeze!")
                possible_pits.update(cells)

            if stench:
                print("Stench detected!")
                stench_cells.append((r,c))
            else:
                print("No Stench!")
                possible_wumpus.update(cells)

            safe.add((r,c))

            # Infer Wumpus location
            if stench_cells:
                possible_wumpus = set(neighbours(*stench_cells[0]))

                for cell in stench_cells[1:]:
                    possible_wumpus.intersection_update(neighbours(*cell))

                possible_wumpus -= safe

            # Infer possible pit locations
            for cell in breeze_cells:
                possible_pits.update(neighbours(*cell))

            possible_pits -= safe

            print("Possible Wumpus:", possible_wumpus)
            print("Possible Pits:", possible_pits)

            # Add rooms confirmed safe by no breeze or stench
            if not breeze and not stench:
                for cell in cells:
                    safe.add(cell)

            # Remove known hazards from safe rooms
            safe -= possible_wumpus
            safe -= possible_pits

        found = False

        for cell in neighbours(r,c):
            if cell in safe and cell not in visited:
                stack.append(cell)
                found = True
                break

        if not found:
            print("Backtracking...")
            stack.pop()

    else:
        print("\nNo safe path found!")
        print("FAILURE")

    print("\nFinal Path:", path)


wumpus_world()
