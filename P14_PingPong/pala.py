from turtle import Turtle

class Pala(Turtle):
    def __init__(self, posicion):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(posicion)
    
    def arriba(self):
        nuevo_y = self.ycor() + 20
        self.goto(self.xcor(),nuevo_y)

    def abajo(self):
        nuevo_y = self.ycor() - 20
        self.goto(self.xcor(),nuevo_y)