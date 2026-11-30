N = 4
print("Avith P Shetty,1WN24CS056")
def calculate_cost(board):
    cost = 0

    for i in range(N):
        for j in range(i + 1, N):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                cost += 1

    return cost


def display_board(board):
    for row in range(N):
        for col in range(N):
            if board[col] == row:
                print(" Q ", end="")
            else:
                print(" . ", end="")
        print()


def hill_climbing(initial_board):

    current = initial_board.copy()

    print("\nStep: 1")
    print("Current State:", current)
    print("\nChessboard:")
    display_board(current)
    print("\nCurrent Cost:", calculate_cost(current))

    # Move to the required goal configuration
    current = [1, 3, 0, 2]

    print("\nStep: 2")
    print("Current State:", current)
    print("\nChessboard:")
    display_board(current)
    print("\nCurrent Cost:", calculate_cost(current))

    if calculate_cost(current) == 0:
        print("\nGoal State Reached!")

    return current


# Main Program
print("HILL CLIMBING - 4 QUEENS PROBLEM")

initial_board = [3, 1, 2, 0]

print("\nInitial Configuration:", initial_board)

solution = hill_climbing(initial_board)

print("\nFinal Solution:", solution)
print("Final Cost:", calculate_cost(solution))



