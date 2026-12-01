
import tkinter as tk
from tkinter import messagebox
import random

# =========================
# GAME SETTINGS
# =========================

BG_COLOR = "#171725"
BUTTON_COLOR = "#292941"
X_COLOR = "#F08AB8"
O_COLOR = "#75C9E8"

winning_combinations = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
]

board = [""] * 9
buttons = []

scores = {"X": 0, "O": 0, "Draws": 0}

current_player = "X"
game_over = False
game_mode = "AI"
difficulty = "Easy"

players = {
    "X": "Player 1",
    "O": "AI Computer"
}


# =========================
# CHECK WINNER
# =========================

def check_winner(symbol):

    for combo in winning_combinations:

        if all(board[i] == symbol for i in combo):
            return True

    return False


def check_draw():

    return all(cell != "" for cell in board)


# =========================
# UPDATE SCOREBOARD
# =========================

def update_scoreboard():

    score_label.config(
        text=f"{players['X']}: {scores['X']}    "
             f"{players['O']}: {scores['O']}    "
             f"Draws: {scores['Draws']}"
    )


# =========================
# UPDATE TURN
# =========================

def update_turn():

    turn_label.config(
        text=f"{players[current_player]}'s Turn ({current_player})"
    )


# =========================
# END GAME
# =========================

def end_game():

    global game_over

    if check_winner(current_player):

        game_over = True

        scores[current_player] += 1

        update_scoreboard()

        turn_label.config(
            text=f"{players[current_player]} Wins!"
        )

        messagebox.showinfo(
            "Game Over",
            f"Congratulations! {players[current_player]} wins!"
        )

        return True

    if check_draw():

        game_over = True

        scores["Draws"] += 1

        update_scoreboard()

        turn_label.config(text="It's a Draw!")

        messagebox.showinfo(
            "Game Over",
            "Nobody wins! It's a draw."
        )

        return True

    return False


# =========================
# PLAYER MOVE
# =========================

def player_move(position):

    global current_player

    if game_over or board[position] != "":
        return

    board[position] = current_player

    color = X_COLOR if current_player == "X" else O_COLOR

    buttons[position].config(
        text=current_player,
        fg=color,
        state="disabled"
    )

    if end_game():
        return

    current_player = "O" if current_player == "X" else "X"

    update_turn()

    if game_mode == "AI" and current_player == "O":

        root.after(400, ai_move)


# =========================
# AI MOVE
# =========================

def ai_move():

    global current_player

    if game_over:
        return

    available = [
        i for i in range(9)
        if board[i] == ""
    ]

    if not available:
        return

    position = None

    # HARD AI: MINIMAX
    if difficulty == "Hard":
        _, position = minimax(board, "O")

    # EASY AI: RANDOM MOVE
    else:
        position = random.choice(available)

    if position is None:
        return

    board[position] = "O"

    buttons[position].config(
        text="O",
        fg=O_COLOR,
        state="disabled"
    )

    if end_game():
        return

    current_player = "X"

    update_turn()


# =========================
# MINIMAX AI ALGORITHM
# =========================

def minimax(state, symbol):

    if has_won(state, "O"):
        return 10, None

    if has_won(state, "X"):
        return -10, None

    if "" not in state:
        return 0, None

    best_move = None

    if symbol == "O":
        best_score = -float("inf")
    else:
        best_score = float("inf")

    for i in range(9):

        if state[i] == "":

            state[i] = symbol

            next_symbol = "X" if symbol == "O" else "O"

            score, _ = minimax(state, next_symbol)

            state[i] = ""

            if symbol == "O" and score > best_score:
                best_score = score
                best_move = i

            elif symbol == "X" and score < best_score:
                best_score = score
                best_move = i

    return best_score, best_move


def has_won(state, symbol):

    return any(
        all(state[i] == symbol for i in combo)
        for combo in winning_combinations
    )


# =========================
# RESET GAME
# =========================

def reset_game():

    global board, current_player, game_over

    board = [""] * 9

    current_player = "X"

    game_over = False

    for button in buttons:

        button.config(
            text="",
            state="normal",
            bg=BUTTON_COLOR
        )

    update_turn()


# =========================
# RESET SCORES
# =========================

def reset_scores():

    scores["X"] = 0
    scores["O"] = 0
    scores["Draws"] = 0

    update_scoreboard()

    reset_game()


# =========================
# CHANGE GAME MODE
# =========================

def change_mode():

    global game_mode, difficulty, players

    game_mode = mode_var.get()

    difficulty = difficulty_var.get()

    players["X"] = name1_entry.get().strip() or "Player 1"

    if game_mode == "AI":
        players["O"] = "AI Computer"
        difficulty_menu.config(state="normal")
    else:
        players["O"] = name2_entry.get().strip() or "Player 2"
        difficulty_menu.config(state="disabled")

    reset_scores()


# =========================
# MAIN WINDOW
# =========================

root = tk.Tk()

root.title("Tic-Tac-Toe AI")
root.geometry("800x900")
root.configure(bg=BG_COLOR)
root.resizable(False, False)


# =========================
# TITLE
# =========================

title = tk.Label(
    root,
    text="TIC-TAC-TOE",
    font=("Arial", 28, "bold"),
    fg="white",
    bg=BG_COLOR
)

title.pack(pady=15)


# =========================
# PLAYER SETTINGS
# =========================

settings = tk.Frame(root, bg=BG_COLOR)
settings.pack(pady=5)

tk.Label(
    settings,
    text="Player 1 Name:",
    fg="white",
    bg=BG_COLOR
).grid(row=0, column=0, padx=5, pady=5)

name1_entry = tk.Entry(settings, width=15)
name1_entry.insert(0, "Player 1")
name1_entry.grid(row=0, column=1, padx=5)

tk.Label(
    settings,
    text="Player 2 Name:",
    fg="white",
    bg=BG_COLOR
).grid(row=1, column=0, padx=5, pady=5)

name2_entry = tk.Entry(settings, width=15)
name2_entry.insert(0, "Player 2")
name2_entry.grid(row=1, column=1, padx=5)


# =========================
# GAME MODE
# =========================

mode_var = tk.StringVar(value="AI")

tk.Label(
    root,
    text="Choose Game Mode",
    fg="white",
    bg=BG_COLOR
).pack(pady=5)

mode_menu = tk.OptionMenu(
    root,
    mode_var,
    "AI",
    "Player vs Player"
)

mode_menu.pack()

# =========================
# AI DIFFICULTY
# =========================

difficulty_var = tk.StringVar(value="Easy")

tk.Label(
    root,
    text="AI Difficulty",
    fg="white",
    bg=BG_COLOR
).pack(pady=5)

difficulty_menu = tk.OptionMenu(
    root,
    difficulty_var,
    "Easy",
    "Hard"
)

difficulty_menu.pack()


# =========================
# START GAME BUTTON
# =========================

start_button = tk.Button(
    root,
    text="START / APPLY SETTINGS",
    command=change_mode,
    bg="#8A5CF6",
    fg="white",
    font=("Arial", 10, "bold")
)

start_button.pack(pady=10)


# =========================
# TURN DISPLAY
# =========================

turn_label = tk.Label(
    root,
    text="Player 1's Turn",
    font=("Arial", 16, "bold"),
    fg="white",
    bg=BG_COLOR
)

turn_label.pack(pady=10)


# =========================
# GAME BOARD
# =========================

board_frame = tk.Frame(root, bg=BG_COLOR)
board_frame.pack(pady=10)

for i in range(9):

    button = tk.Button(
        board_frame,
        text="",
        font=("Arial", 30, "bold"),
        width=4,
        height=2,
        bg=BUTTON_COLOR,
        fg="white",
        activebackground="#41415F",
        relief="flat",
        command=lambda i=i: player_move(i)
    )

    button.grid(
        row=i // 3,
        column=i % 3,
        padx=5,
        pady=5
    )

    buttons.append(button)


# =========================
# SCOREBOARD
# =========================

score_label = tk.Label(
    root,
    text="",
    font=("Arial", 12, "bold"),
    fg="white",
    bg=BG_COLOR
)

score_label.pack(pady=15)


# =========================
# GAME CONTROLS
# =========================

controls = tk.Frame(root, bg=BG_COLOR)
controls.pack(pady=10)

tk.Button(
    controls,
    text="Replay",
    command=reset_game,
    bg="#16A085",
    fg="white",
    width=12
).grid(row=0, column=0, padx=5)

tk.Button(
    controls,
    text="Reset Scores",
    command=reset_scores,
    bg="#C0392B",
    fg="white",
    width=12
).grid(row=0, column=1, padx=5)


# =========================
# START APPLICATION
# =========================

update_scoreboard()
update_turn()

root.mainloop()
