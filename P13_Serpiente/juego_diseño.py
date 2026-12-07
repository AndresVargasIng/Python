from turtle import Turtle, Screen
from serpiente import Serpiente
from comida import Comida
from puntaje import Puntaje
import time 

pantalla = Screen()
pantalla.setup(600, 600)
pantalla.bgcolor("grey")
pantalla.title("juego de la Serpiente.")


serpiente = Serpiente()
comida = Comida()
puntaje = Puntaje()

pantalla.listen()
pantalla.onkey(serpiente.up,"Up")
pantalla.onkey(serpiente.down,"Down")
pantalla.onkey(serpiente.left,"Left")
pantalla.onkey(serpiente.right,"Right")
   
juego_on = True
while juego_on:  
    pantalla.update()
    time.sleep(0.05) 
    serpiente.mover()
    
    # detectar que la serpiente tomo la comida
    if serpiente.cabeza.distance(comida) < 15:
        comida.cambio()
        serpiente.extender()
        puntaje.incremento()
    
    # detectar limites osea paredes cabeza 
    if serpiente.cabeza.xcor() > 280 or serpiente.cabeza.xcor() < -280 or serpiente.cabeza.ycor() > 280 or serpiente.cabeza.ycor() < -280:
        juego_on = False
        puntaje.juego_terminado()
    
    # detectar limites con la parte trasera
    for segmento in serpiente.segmento[1:]:
        if segmento == serpiente.cabeza:
            pass
        if serpiente.cabeza.distance(segmento) < 10:
            juego_on = False
            puntaje.juego_terminado()    
    
pantalla.exitonclick()