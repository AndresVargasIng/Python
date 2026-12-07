from turtle import Turtle

posicion = "center"
fuente = ("Arial", 23, "normal")

class Puntaje(Turtle):
    def __init__(self):
        super().__init__()
        self.puntos = 0
        self.color("green")
        self.penup()
        self.goto(0,260)
        self.ver_puntaje()
        self.hideturtle()
        
    def ver_puntaje(self):
        self.write(f"Puntaje: {self.puntos}", align = posicion, font = fuente)
    
    def juego_terminado(self):
        self.color("red")
        self.goto(0,0)
        self.write("Game Over",align = posicion, font = fuente)
        
    def incremento(self):
        self.puntos += 1
        self.clear()
        self.ver_puntaje()
        
        