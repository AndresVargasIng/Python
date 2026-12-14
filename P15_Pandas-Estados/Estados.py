import turtle
import pandas

pantalla = turtle.Screen()
pantalla.title("U.S Juego!!")
imagen = "./P15_Pandas-Estados/Mapa.gif"
pantalla.addshape(imagen)
turtle.shape(imagen)

dato = pandas.read_csv("./P15_Pandas-Estados/Ubicacion.csv")
todos_estados = dato.estado.to_list()
estados_adivinados = []

while len(estados_adivinados) < 50:
    respuesta_estado = pantalla.textinput(title = f"{len(estados_adivinados)}/50 estados adivinados!", prompt = "cual es el nombre de otro estado? ")
    print(respuesta_estado)
    
    if respuesta_estado == "Exit":
        break

    # si el nombre estado esta en la lista de Ubicacion.csv
    if respuesta_estado in todos_estados:
        estados_adivinados.append(respuesta_estado)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        dato_estado = dato[dato.estado == respuesta_estado]
        t.goto(dato_estado.x.item(), dato_estado.y.item())
        t.write(respuesta_estado)
        

pantalla.exitonclick()

