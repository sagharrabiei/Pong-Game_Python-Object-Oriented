from tkinter import PhotoImage
from turtle import  Screen
from paddle import Paddle
from scoreboard import ScoreBoard
from ball import Ball
import time

screen = Screen()
screen.tracer(0)
screen.setup(width=800,height=600)
screen.title("Ping Pong Game")
root = screen.getcanvas().winfo_toplevel()
root.iconphoto(False, PhotoImage(file="icons8-ping-pong-48.png"))
screen.bgcolor("black")


paddle1 = Paddle((350,0))
paddle2 = Paddle((-350,0))
ball = Ball()
ball.goto(0, 0)
scoreboard = ScoreBoard()

screen.listen()

screen.onkey(paddle1.goup, key="Up")
screen.onkey(paddle1.godown, key="Down")
screen.onkey(paddle2.goup, key="w")
screen.onkey(paddle2.godown, key="s")




game_is_on = True
while game_is_on:

    screen.update()
    time.sleep(ball.speed_move)
    ball.move()

    #if hit the above or below wall, bounce the ball back
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    #collision of ball with the paddle1 and paddle2 (paddle1 means on the right side)
    if ball.distance(paddle1) < 50 or ball.distance(paddle2) < 50 :
        ball.bounce_x()

    #missing the ball by player1
    if ball.xcor() > 380 :
        scoreboard.player2_increase_score()
        ball.reset_position()
        ball.bounce_x() #gives the ball to the other player

    #missing the ball by player2
    if ball.xcor() < -380:
        scoreboard.player1_increase_score()
        ball.reset_position()
        ball.bounce_x() #gives the ball to the other player







screen.exitonclick()