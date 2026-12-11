from turtle import Turtle

class Balon(Turtle):
    def __init__(self):
        super().__init__()
        self.color("orange")
        self.shape("circle")
        self.penup()
        self.x_mover = 10
        self.y_mover = 10
        self.velocidad = 0.1
    
    def mover(self):
        new_x = self.xcor() + self.x_mover
        new_y = self.ycor() + self.y_mover
        self.goto(new_x,new_y)
        
    def rebote_y(self):
        self.y_mover *= -1
    
    def rebote_x(self):
        self.x_mover *= -1
        self.velocidad *= 0.9
    
    def reinicio_posicion(self):
        self.goto(0,0)
        self.velocidad = 0.1
        self.rebote_x()