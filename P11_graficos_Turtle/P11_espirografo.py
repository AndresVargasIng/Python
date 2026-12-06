import turtle as t # importar libreria con el alias t
import random

tom = t.Turtle() # nombre de la tortuga que va a hacer el dibujo
t.colormode(255) # permite utilizar colores RGB entre 0 y 255

def random_color():
    r = random.randint(0, 255)   # generar valor rojo
    g = random.randint(0 , 255)  # generar valor verde
    b = random.randint(0, 255)   # generar valor azul
    color = (r,g,b) # juntar los valores en una tupla
    return color

tom.speed("fastest") # configuracion de velocidad

def espirografo(tamaño_grafo):
    for _ in range(int(360 / tamaño_grafo)): # se calcula cuabtos circulos se dibuja en enteros (int) 
        tom.color(random_color())
        tom.circle(100) # dibujar circulo con tamaño de 100pixeles
        tom.setheading(tom.heading() + tamaño_grafo) # establece direccion de la tortuga 

espirografo(5) # direccion: 5 grados entre circulos

pantalla = t.Screen() # crea ventana 
pantalla.exitonclick()  # mantener la ventana abierta hasta hacer click