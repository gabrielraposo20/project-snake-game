from turtle import Turtle

STARTING_POSITIONS = [(0,0), (-20,0), (-40, 0)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake(Turtle):
    def __init__(self):
        super().__init__()
        self.snake_bodies = []
        self.create_snake()
        self.head = self.snake_bodies[0]


    def create_snake(self):
        for position in STARTING_POSITIONS:
            self.add_segment(position)
    
    
    def add_segment(self, position):
        snake_body = Turtle(shape="square")
        snake_body.color("white")
        snake_body.penup()
        snake_body.goto(position)
        self.snake_bodies.append(snake_body)

    
    def extend(self):
        self.add_segment(self.snake_bodies[-1].position())
    
    
    def move(self):
        for body_num in range(len(self.snake_bodies) - 1, 0, -1):
            new_x = self.snake_bodies[body_num - 1].xcor()
            new_y = self.snake_bodies[body_num - 1].ycor()
            self.snake_bodies[body_num].goto(new_x, new_y)

        self.head.forward(MOVE_DISTANCE)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
            if self.head.heading() != LEFT:
                self.head.setheading(RIGHT)

    

