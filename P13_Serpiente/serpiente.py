from turtle import Turtle

posicion_inicial = [(0,0),(-20,0),(-40,0)] # tupla de posiciones 3 cuadros
distancia = 20
up = 90
down = 270
left = 180
right = 0

class Serpiente:
    def __init__(self):
        self.segmento = []
        self.crear_serpiente()
        self.cabeza = self.segmento[0]
        
    def crear_serpiente(self):
        for posicion in posicion_inicial: # crear los cuadros con la posicion de la tupla 
            self.añadir_segmento(posicion)
    
    def añadir_segmento(self, posicion):#extender serpiente
        nuevo_segmento = Turtle("square")
        nuevo_segmento.color("white")
        nuevo_segmento.penup()
        nuevo_segmento.goto(posicion)
        self.segmento.append(nuevo_segmento)
        
    def extender(self): # extender serpiente cuendo tome la comida
        self.añadir_segmento(self.segmento[-1].position())
        
    
    def mover(self): # movimiemto de la serpiente
        for seg_mun in range(len(self.segmento)-1,0,-1): 
                nuevo_x = self.segmento[seg_mun-1].xcor()
                nuevo_y = self.segmento[seg_mun-1].ycor()
                self.segmento[seg_mun].goto(nuevo_x,nuevo_y)
        self.cabeza.forward(distancia)
    
    def up(self):
        if self.cabeza.heading() != down:
            self.cabeza.setheading(up)
        
    def down(self):
        if self.cabeza.heading() != up:
            self.cabeza.setheading(down)
        
    def left(self):
        if self.cabeza.heading() != right:
            self.cabeza.setheading(left)
        
    def right(self):
        if self.cabeza.heading() != left:
            self.cabeza.setheading(right)
            
            
    
        