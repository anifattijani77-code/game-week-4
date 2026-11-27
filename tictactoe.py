import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic-Tac-Toe")
root.resizable(False, False)

current_player = "X"
buttons = [[None, None, None], [None, None, None], [None, None, None]]

def check_winner():
    for i in range(3):
        if (
            buttons[i][0]["text"] != ""
            and buttons[i][0]["text"]
            == buttons[i][1]["text"]
            == buttons[i][2]["text"]
        ):
            return True

        if (
            buttons[0][i]["text"] != ""
            and buttons[0][i]["text"]
            == buttons[1][i]["text"]
            == buttons[2][i]["text"]
        ):
            return True

    if (
        buttons[0][0]["text"]
        == buttons[1][1]["text"]
        == buttons[2][2]["text"]
        != ""
    ):
        return True

    if (
        buttons[0][2]["text"]
        == buttons[1][1]["text"]
        == buttons[2][0]["text"]
        != ""
    ):
        return True

    return False


def check_draw():
    for row in buttons:
        for btn in row:
            if btn["text"] == "":
                return False
    return True

def reset_board():
    global current_player
    current_player = "X"
    for row in buttons:
        for btn in row:
            btn.config(text="", bg="SystemButtonFace")

def on_click(row, col):
    global current_player


    if buttons[row][col]["text"] == "":
        buttons[row][col]["text"] = current_player
        buttons[row][col]["fg"] = "#1E88E5" if current_player == "X" else "#E53935"

        if check_winner():
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            reset_board()
        elif check_draw():
            messagebox.showinfo("Game Over", "It's a tie!")
            reset_board()
        else:

            current_player = "O" if current_player == "X" else "X"

for r in range(3):
    for c in range(3):
        btn = tk.Button (
            root,
            text="",
            font=("Arial", 36,"bold"),
            width = 4,
            height=2,
            command=lambda r=r, c=c: on_click(r, c)
        )
        btn.grid(row=r, column=c, padx=5, pady=5)
        buttons[r][c] = btn

root.mainloop()