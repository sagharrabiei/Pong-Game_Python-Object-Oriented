from turtle import Turtle


class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.goto(0,260)
        self.color("white")
        self.player1_score = 0
        self.player2_score = 0
        self.write(f"Score:{self.player2_score} | {self.player1_score}",align="center",font=("Courier",24,"normal"))

    def player1_increase_score(self):
        self.clear()
        self.player1_score += 1
        self.write(f"Score:{self.player2_score} | {self.player1_score}", align="center", font=("Courier", 24, "normal"))

    def player2_increase_score(self):
        self.clear()
        self.player2_score += 1
        self.write(f"Score:{self.player2_score} | {self.player1_score}", align="center", font=("Courier", 24, "normal"))