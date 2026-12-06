import turtle as t # importar libreria con el alias t

tom = t.Turtle() # nombre de la tortuga que va a hacer el dibujo

def dibujo(num_lados):
    angulo = 360/ num_lados # calcula cuanto debej girar la tortuga para formar la figura.
    for _ in range(num_lados):
        tom.forward(100) # se mueve 100 pixeles despues de la figura
        tom.right(angulo)
        
for sitio_marcado in range(3,11): # va a repetir la funcion dibujo() del 3 al 10 lados-
    dibujo(sitio_marcado)