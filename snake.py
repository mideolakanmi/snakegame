from turtle import Turtle, Screen, position, time



STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]

UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

MOVE_DISTANCE = 20

class Snake: 
    def __init__(self):
        self.segment = []
        self.create_snake()

    def create_snake(self):
        for position in STARTING_POSITIONS:
            new_segment = Turtle("square")
            new_segment.color("white")  
            new_segment.penup()
            new_segment.goto(position)
            self.segment.append(new_segment)

    def move(self):
        for seg in range(len(self.segment) - 1, 0, -1):
            new_x = self.segment[seg - 1].xcor()
            new_y = self.segment[seg - 1].ycor()
            self.segment[seg].goto(new_x, new_y)
        self.segment[0].forward(MOVE_DISTANCE)
    
    def up(self):
        if self.segment[0].heading() != 270:
            self.segment[0].setheading(90)
    
    def down(self):
        if self.segment[0].heading() != 90:
            self.segment[0].setheading(270)
    
    def left(self):
        if self.segment[0].heading() != 0:
            self.segment[0].setheading(180)

    def right(self):
        if self.segment[0].heading() != 180:
            self.segment[0].setheading(0)

    def add_segment(self, position):
        new_segment = Turtle("square")
        new_segment.color("white")  
        new_segment.penup()
        new_segment.goto(position)
        self.segment.append(new_segment)

    def reset(self):
        for each_snake in self.segment:
             each_snake.goto(1000, 1000)
        self.segment.clear()
        self.create_snake()
        self.head = self.segment[0]

    def extend(self):
        new_segment = Turtle("square")
        new_segment.color("white")  
        new_segment.penup()
        new_segment.goto(self.segment[-1].position())
        self.segment.append(new_segment)