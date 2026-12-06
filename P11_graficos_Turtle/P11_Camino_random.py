import turtle as t
import random

tom = t.Turtle()

colores = ["red", "blue", "green", "yellow", "purple",
           "orange", "pink", "cyan", "magenta", "black",
           "brown", "gold", "lime", "coral", "violet"]
direcciones = [0,90,180,270]
tom.pensize(15)
tom.speed("fastest")


for _ in range(200):
    tom.color(random.choice(colores))
    tom.forward(30)
    tom.setheading(random.choice(direcciones))