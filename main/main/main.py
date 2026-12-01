
import random

# TIC-TAC-TOE GAME
winning_combinations = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
)

scores = {
    "X": 0,
    "O": 0,
    "Draws": 0
}


# BOARD
def reset_board():
    return ["1", "2", "3",
            "4", "5", "6",
            "7", "8", "9"]


def display_board(board):
    print()
    print(board[0], "|", board[1], "|", board[2])
    print(board[3], "|", board[4], "|", board[5])
    print(board[6], "|", board[7], "|", board[8])
    print()

# CHECK WINNER

def check_winner(board, symbol):

    for combination in winning_combinations:

        if all(board[i] == symbol for i in combination):
            return True

    return False


# =========================
# PLAYER MOVE
# =========================

def player_move(board, symbol, name):

    while True:

        choice = input(f"{name} ({symbol}), choose a position (1-9): ")
        if not choice.isdigit():
            print("Please enter a number.")
            continue

        position = int(choice) - 1

        if position < 0 or position > 8:
            print("Choose between 1 and 9.")
            continue

        if board[position] in ("X", "O"):
            print("Position already taken!")
            continue

        board[position] = symbol
        break


# =========================
# AI MOVE
# =========================

def ai_move(board):

    print("\nAI is thinking...")
    # 1. Check if AI can win
    for i in range(9):

        if board[i] not in ("X", "O"):

            board[i] = "O"

            if check_winner(board, "O"):
                print("AI found a winning move!")
                return

            board[i] = str(i + 1)

    # 2. Block the player's winning move
    for i in range(9):

        if board[i] not in ("X", "O"):
            board[i] = "X"
            if check_winner(board, "X"):
                board[i] = "O"
                print("AI blocked your move!")
                return

            board[i] = str(i + 1)

    # 3. Take the center if available
    if board[4] == "5":
        board[4] = "O"
        return

    # 4. Choose a random available position
    available = [
        i for i in range(9)
        if board[i] not in ("X", "O")
    ]

    if available:
        position = random.choice(available)
        board[position] = "O"


# SCOREBOARD
def display_scoreboard():

    print("\n========== SCOREBOARD ==========")
    print("Player X:", scores["X"])
    print("Player O:", scores["O"])
    print("Draws:", scores["Draws"])
    print("================================")


# GAME SETUP
print("Welcome to Tic-Tac-Toe!")

print("\nChoose Game Mode:")
print("1. Player vs Player")
print("2. Player vs AI")

while True:

    mode = input("Select 1 or 2: ")

    if mode in ("1", "2"):
        break

    print("Please choose 1 or 2.")

player1 = input("\nEnter Player 1 name: ")

if mode == "1":
    player2 = input("Enter Player 2 name: ")
else:
    player2 = "AI Computer"

players = {
    "X": player1,
    "O": player2
}


# MAIN GAME LOOP
while True:

    board = reset_board()

    current_player = "X"

    print("\nNew Game Started!")

    # Play one round
    while True:

        display_board()

        print("\nCurrent turn:", players[current_player])

        # AI turn
        if mode == "2" and current_player == "O":

            ai_move(board)

        # Human turn
        else:

            player_move(
                board,
                current_player,
                players[current_player]
            )

        # Check winner
        if check_winner(board, current_player):

            display_board()

            print(players[current_player], "wins!")

            scores[current_player] += 1
            break

        # Check draw
        if all(cell in ("X", "O") for cell in board):

            display_board()

            print("It's a draw!")

            scores["Draws"] += 1
            break

        # Switch turns
        current_player = (
            "O" if current_player == "X" else "X"
        )

    # Display scores
    display_scoreboard()

    # Replay
    replay = input("\nPlay another round? (yes/no): ")

    if replay.lower() not in ("yes", "y"):
        break


print("\nFinal Scores:")
display_scoreboard()

print("\nThanks for playing!")
