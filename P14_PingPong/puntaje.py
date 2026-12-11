from turtle import Turtle

class Puntaje(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.isq_puntaje = 0
        self.d_puntaje = 0
        self.mostrar_puntaje()
        
    def mostrar_puntaje(self):
        self.clear()
        self.goto(-100,200)
        self.write(self.isq_puntaje, align="center", font=("Courier",80,"normal"))
        self.goto(100,200)
        self.write(self.d_puntaje, align="center", font=("Courier",80,"normal"))
    
    def isq_punto(self):
        self.isq_puntaje += 1
        self.mostrar_puntaje()
    
    def d_punto(self):
        self.d_puntaje += 1
        self.mostrar_puntaje()
        