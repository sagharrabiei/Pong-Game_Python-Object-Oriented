from turtle import Turtle,Screen
screen = Screen()

class Paddle(Turtle):
    def __init__(self,position):
        super().__init__()

        self.shape("square")
        self.speed("fastest")
        self.penup()
        self.turtlesize(stretch_wid=5, stretch_len=1)
        self.color("white")
        self.goto(position)




    def goup(self):
        if self.ycor() < 240:
            current_pos = list(self.position())
            current_pos[1] += 30
            self.goto(current_pos[0],current_pos[1])



    def godown(self):
        if self.ycor() > -240:
            current_pos = list(self.position())
            current_pos[1] -= 30
            self.goto(current_pos[0],current_pos[1])
