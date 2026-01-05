from tkinter import *
import random

SIZE = 4
CELL = 105
PADDING = 5

class Play2048(Tk):
    def __init__(self):
        super().__init__()

        self.title("2048 - Python")
        self.minsize(430, 470)

        self.score = 0
        self.high_score = 0

        self.score_var = StringVar(value="0")
        self.high_var = StringVar(value="0")

        # Top bar
        top = Frame(self)
        top.pack(pady=5)

        Button(top, text="New Game", font=("Arial", 14),
               command=self.new_game).grid(row=0, column=0, padx=5)

        Label(top, text="Score:", font=("Arial", 14)).grid(row=0, column=1)
        Label(top, textvariable=self.score_var, font=("Arial", 14)).grid(row=0, column=2)

        Label(top, text="Best:", font=("Arial", 14)).grid(row=0, column=3)
        Label(top, textvariable=self.high_var, font=("Arial", 14)).grid(row=0, column=4)

        self.canvas = Canvas(self, width=410, height=410, bg="#bbada0")
        self.canvas.pack()

        self.bind_all("<Key>", self.move)

        self.new_game()

    def new_game(self):
        self.score = 0
        self.score_var.set("0")

        self.board = [[0]*SIZE for _ in range(SIZE)]

        self.add_tile()
        self.add_tile()
        self.draw()

    def add_tile(self):
        empty = [(r, c) for r in range(SIZE) for c in range(SIZE) if self.board[r][c] == 0]
        if empty:
            r, c = random.choice(empty)
            self.board[r][c] = 4 if random.random() < 0.1 else 2

    def draw(self):
        self.canvas.delete("all")
        for r in range(SIZE):
            for c in range(SIZE):
                x1 = c * CELL
                y1 = r * CELL
                x2 = x1 + CELL - PADDING
                y2 = y1 + CELL - PADDING

                val = self.board[r][c]
                color = self.get_color(val)

                self.canvas.create_rectangle(x1, y1, x2, y2,
                                             fill=color, outline="")

                if val:
                    self.canvas.create_text((x1+x2)//2, (y1+y2)//2,
                                            text=str(val),
                                            font=("Arial", 32, "bold"),
                                            fill="#776e65")

    def get_color(self, n):
        colors = {
            0: "#cdc1b4", 2: "#eee4da", 4: "#ede0c8",
            8: "#f2b179", 16: "#f59563", 32: "#f67c5f",
            64: "#f65e3b", 128: "#edcf72", 256: "#edcc61",
            512: "#edc850", 1024: "#edc53f", 2048: "#edc22e"
        }
        return colors.get(n, "#3c3a32")

    def compress(self, row):
        new = [i for i in row if i != 0]
        new += [0] * (SIZE - len(new))
        return new

    def merge(self, row):
        for i in range(SIZE-1):
            if row[i] == row[i+1] and row[i] != 0:
                row[i] *= 2
                self.score += row[i]
                row[i+1] = 0
        return row

    def move_left(self):
        moved = False
        for i in range(SIZE):
            row = self.board[i]
            new = self.compress(row)
            new = self.merge(new)
            new = self.compress(new)
            if new != row:
                moved = True
            self.board[i] = new
        return moved

    def move_right(self):
        self.board = [row[::-1] for row in self.board]
        moved = self.move_left()
        self.board = [row[::-1] for row in self.board]
        return moved

    def move_up(self):
        self.board = list(map(list, zip(*self.board)))
        moved = self.move_left()
        self.board = list(map(list, zip(*self.board)))
        return moved

    def move_down(self):
        self.board = list(map(list, zip(*self.board)))
        moved = self.move_right()
        self.board = list(map(list, zip(*self.board)))
        return moved

    def move(self, event):
        moved = False
        if event.keysym == "Left":
            moved = self.move_left()
        elif event.keysym == "Right":
            moved = self.move_right()
        elif event.keysym == "Up":
            moved = self.move_up()
        elif event.keysym == "Down":
            moved = self.move_down()

        if moved:
            self.add_tile()
            self.draw()
            self.score_var.set(str(self.score))

            if self.score > self.high_score:
                self.high_score = self.score
                self.high_var.set(str(self.high_score))

            if self.is_game_over():
                self.game_over()

    def is_game_over(self):
        for r in range(SIZE):
            for c in range(SIZE):
                if self.board[r][c] == 0:
                    return False
                if c < SIZE-1 and self.board[r][c] == self.board[r][c+1]:
                    return False
                if r < SIZE-1 and self.board[r][c] == self.board[r+1][c]:
                    return False
        return True

    def game_over(self):
        self.canvas.create_rectangle(0, 0, 410, 410,
                                     fill="black", stipple="gray50")
        self.canvas.create_text(205, 205,
                                text="GAME OVER",
                                font=("Arial", 40, "bold"),
                                fill="white")

if __name__ == "__main__":
    app = Play2048()
    app.mainloop()
