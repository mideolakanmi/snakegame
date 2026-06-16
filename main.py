from turtle import Turtle, Screen
import time
from food import Food
from scoreboard import Scoreboard
from snake import Snake

snake = Snake() 
food = Food()
scoreboard = Scoreboard()

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Xenzia")
screen.tracer(0)
screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_is_on = True

while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

    # Detect collision with food
    if snake.segment[0].distance(food) < 15:
        food.refresh()
        snake.extend()
        scoreboard.increase_score()

    # Detect collision with wall
    if snake.segment[0].xcor() > 290 or snake.segment[0].xcor() < -290 or snake.segment[0].ycor() > 290 or snake.segment[0].ycor() < -290:
      
        scoreboard.reset()
        snake.reset()

    # Detect collision with tail   
    for segment in snake.segment[1:]:
        if snake.segment[0].distance(segment) < 10:
            
            scoreboard.reset()
            snake.reset()

screen.exitonclick()