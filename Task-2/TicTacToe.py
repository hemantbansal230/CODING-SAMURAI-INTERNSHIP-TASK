import tkinter as tk
from tkinter import messagebox
import math

def check_winner(board, player):
    for row in board:
        if all(cell == player for cell in row):
            return True
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)) or \
       all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def check_draw(board):
    return all(cell != " " for row in board for cell in row)

def minimax(board, depth, is_maximizing, ai, human):
    if check_winner(board, ai):
        return 10 - depth
    if check_winner(board, human):
        return -10 + depth
    if check_draw(board):
        return 0
    if is_maximizing:
        best_score = -math.inf
        for r in range(3):
            for c in range(3):
                if board[r][c] == " ":
                    board[r][c] = ai
                    score = minimax(board, depth + 1, False, ai, human)
                    board[r][c] = " "
                    best_score = max(best_score, score)
        return best_score
    else:
        best_score = math.inf
        for r in range(3):
            for c in range(3):
                if board[r][c] == " ":
                    board[r][c] = human
                    score = minimax(board, depth + 1, True, ai, human)
                    board[r][c] = " "
                    best_score = min(best_score, score)
        return best_score

def find_best_move(board, ai, human):
    best_score = -math.inf
    best_move = None
    for r in range(3):
        for c in range(3):
            if board[r][c] == " ":
                board[r][c] = ai
                score = minimax(board, 0, False, ai, human)
                board[r][c] = " "
                if score > best_score:
                    best_score = score
                    best_move = (r, c)
    return best_move

class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe - Stylish AI")
        self.root.geometry("500x600")
        self.root.config(bg="#1e1e2f")
        self.center_frame = tk.Frame(root, bg="#1e1e2f")
        self.center_frame.pack(expand=True)
        self.title_label = tk.Label(
            self.center_frame, text="✨ Tic Tac Toe ✨", 
            font=("Comic Sans MS", 30, "bold"), fg="#FFD700", bg="#1e1e2f"
        )
        self.title_label.grid(row=0, column=0, columnspan=3, pady=30)
        self.choice_label = tk.Label(
            self.center_frame, text="Choose your side:", 
            font=("Arial", 16, "bold"), fg="#00CED1", bg="#1e1e2f"
        )
        self.choice_label.grid(row=1, column=0, columnspan=3, pady=15)
        self.x_button = self.make_button("X", lambda: self.start_game("X"))
        self.x_button.grid(row=2, column=0, pady=10, padx=15)
        self.o_button = self.make_button("O", lambda: self.start_game("O"))
        self.o_button.grid(row=2, column=2, pady=10, padx=15)
        self.board_frame = tk.Frame(self.center_frame, bg="#1e1e2f")
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        self.board = [[" " for _ in range(3)] for _ in range(3)]

    def make_button(self, text, cmd):
        return tk.Button(
            self.center_frame, text=text, font=("Arial", 18, "bold"),
            width=6, height=2, bg="#333", fg="white", activebackground="#555",
            relief="flat", overrelief="ridge", command=cmd, cursor="hand2"
        )

    def start_game(self, choice):
        self.human = choice
        self.ai = "O" if choice == "X" else "X"
        self.choice_label.grid_forget()
        self.x_button.grid_forget()
        self.o_button.grid_forget()
        self.board_frame.grid(row=3, column=0, columnspan=3, pady=20)
        for r in range(3):
            for c in range(3):
                btn = tk.Button(
                    self.board_frame, text=" ", font=("Arial", 22, "bold"),
                    width=6, height=3, bg="#2F4F4F", fg="white",
                    activebackground="#444", relief="groove",
                    command=lambda r=r, c=c: self.player_move(r, c), cursor="hand2"
                )
                btn.grid(row=r, column=c, padx=8, pady=8)
                self.buttons[r][c] = btn
        if self.ai == "X":
            self.ai_move()

    def player_move(self, r, c):
        if self.board[r][c] == " ":
            self.board[r][c] = self.human
            self.buttons[r][c].config(
                text=self.human, state="disabled", disabledforeground="#00FF7F"
            )
            if check_winner(self.board, self.human):
                messagebox.showinfo("Game Over", "🎉 You win!")
                self.reset_game()
                return
            if check_draw(self.board):
                messagebox.showinfo("Game Over", "🤝 It's a draw!")
                self.reset_game()
                return
            self.ai_move()

    def ai_move(self):
        move = find_best_move(self.board, self.ai, self.human)
        if move:
            r, c = move
            self.board[r][c] = self.ai
            self.buttons[r][c].config(
                text=self.ai, state="disabled", disabledforeground="#FF4500"
            )
            if check_winner(self.board, self.ai):
                messagebox.showinfo("Game Over", "🤖 AI wins!")
                self.reset_game()
                return
            if check_draw(self.board):
                messagebox.showinfo("Game Over", "🤝 It's a draw!")
                self.reset_game()

    def reset_game(self):
        self.root.destroy()
        main()

def main():
    root = tk.Tk()
    app = TicTacToeApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()