
import random

def fitness(board):
    n = len(board)
    attacks = 0

    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                attacks += 1

    return n * (n - 1) // 2 - attacks


def print_board(board):
    n = len(board)

    for i in range(n):
        for j in range(n):
            if board[j] == i:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


def crossover(p1, p2):
    n = len(p1)

    if n == 1:
        return p1.copy()

    point = random.randint(1, n - 1)

    child = p1[:point] + p2[point:]
    return child


def mutation(board):
    n = len(board)

    if random.random() < 0.2:
        col = random.randint(0, n - 1)
        row = random.randint(0, n - 1)
        board[col] = row

    return board


def genetic_algorithm(n, population_size, max_generations):

    population = []

    for i in range(population_size):
        board = [random.randint(0, n - 1) for j in range(n)]
        population.append(board)

    print("Initial State:")
    print_board(population[0])

    best_path = []
    max_fitness = n * (n - 1) // 2

    for generation in range(max_generations + 1):

        population.sort(key=fitness, reverse=True)

        best = population[0]
        best_fit = fitness(best)

        best_path.append(best.copy())

        print("\nGeneration:", generation)
        print("Best Chromosome:", best)
        print("Fitness:", best_fit)

        if best_fit == max_fitness:
            print("\nGoal State:")
            print_board(best)

            print("Number of Iterations:", generation)

            print("\nSolution Path:")
            for i, state in enumerate(best_path):
                print("Generation", i, ":", state)

            return

        # Selection
        parent1 = population[0]
        parent2 = population[1]

        new_population = [best.copy()]

        # Crossover and Mutation
        while len(new_population) < population_size:
            child = crossover(parent1, parent2)
            child = mutation(child)
            new_population.append(child)

        population = new_population

    print("\nFailure! Solution not found.")
    print("Number of Iterations:", max_generations)


n = int(input("Enter number of queens: "))
population_size = int(input("Enter population size: "))
max_generations = int(input("Enter maximum generations: "))

if n < 1 or population_size < 2 or max_generations < 0:
    print("Invalid input.")
elif n == 2 or n == 3:
    print("Failure! No solution exists for N =", n)
else:
    genetic_algorithm(n, population_size, max_generations)
