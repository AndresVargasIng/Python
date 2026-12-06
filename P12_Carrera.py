from turtle import Turtle, Screen
import random

carrera_comenzo = False # controla el comienzo de la carrera
pantalla = Screen()
pantalla.setup(500,400) # pixeles tamaño pantalla
# preguntas usuario de la apuesta
apuesta_usuario = pantalla.textinput(title="hacer apuesta: ", prompt="Quien ganara la carrera? seleccione color: ")
# crear colores con listas y tambien las posiciones en y
colores = ["red", "blue", "yellow", "green", "orange", "purple"]
y_posiciones = [-70,-40,-10,20,50,80]
# lista para gardar las tortugas
todas_tortugas = []

# crear las 6 tortugas utilizando ciclo for
for inicio_tortugas in range(0,6):
    nueva_tortuga = Turtle(shape="turtle") # crear una tortuga
    nueva_tortuga.color(colores[inicio_tortugas]) # asignar color
    nueva_tortuga.penup()
    nueva_tortuga.goto(x=-230, y=y_posiciones[inicio_tortugas]) # ubicar cada tortuga en su posicion inicial
    todas_tortugas.append(nueva_tortuga) # guardar tortugas en la lista creada
    
   
if apuesta_usuario: # si realizo la apuesta comenzar la carrera
    carrera_comenzo = True
     
while carrera_comenzo:
    
    for tortuga in todas_tortugas:
        if tortuga.xcor() > 230: # comprobar si alguna tortuga llego a la meta
            carrera_comenzo = False
            color_ganador = tortuga.pencolor()
            if color_ganador == apuesta_usuario: # comprobar si usuario dio con el ganador de la carrera
                print(f"Ganador!  la tortuga {color_ganador} gano la carrera !")
            else:
                print(f"Perdio!!  la tortuga {color_ganador} gano la carrera !!")
        # mover la distancia hacia adelante    
        distancia_random = random.randint(0,10) # generar avance aleatorio a cada tortuga
        tortuga.forward(distancia_random) 
    


pantalla.exitonclick()