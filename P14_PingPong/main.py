from turtle import Screen, Turtle
from pala import Pala
from balon import Balon
from puntaje import Puntaje
import time

pantalla = Screen()
pantalla.bgcolor("black")
pantalla.setup(800,600)
pantalla.title("PingPong!!")
pantalla.tracer(0)

d_pala = Pala((350,0))
isq_pala = Pala((-350,0))
balon = Balon()
puntaje = Puntaje()

    
pantalla.listen()
pantalla.onkey(d_pala.arriba, "Up")
pantalla.onkey(d_pala.abajo, "Down")
pantalla.onkey(isq_pala.arriba, "w")
pantalla.onkey(isq_pala.abajo, "s")

juego_on = True
while juego_on:
    time.sleep(balon.velocidad)
    pantalla.update()
    balon.mover()
    
    # detectar limite pared
    if balon.ycor() > 280 or balon.ycor() < -300:
        balon.rebote_y()
        
    # detectaer limite con la pala
    if balon.distance(d_pala) < 50 and balon.xcor() > 320 or balon.distance(isq_pala) < 50 and balon.xcor() < -320:
        balon.rebote_x()
    
    # detectar que la pala D fallo - se paso
    if balon.xcor() > 380:
        balon.reinicio_posicion()
        puntaje.isq_punto()
    # detectar que la pala ISQ fallo - se paso
    if balon.xcor() < -380:
        balon.reinicio_posicion()
        puntaje.d_punto()
    
        

pantalla.exitonclick()

