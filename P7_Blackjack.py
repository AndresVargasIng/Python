import random 

def seleccion_carta(): #funcion para seleccionar una carta aleatoria de esa lista 
    cartas = [11,2,3,4,5,6,7,8,9,10,10,10,10]
    carta = random.choice(cartas)
    return carta

usuario_carta = [] # contenrdores iniciales en 0
sistema_carta = []

for _ in range(2):
    usuario_carta.append(seleccion_carta())
    sistema_carta.append(seleccion_carta())
    

def calcular_puntaje(cartas): #calcular el puntaje de las cartas y restricciones si la suma de las cartas da mayor a 21
    if sum(cartas) == 21 and len(cartas) == 2:
        return 0
    if 11 in cartas and sum(cartas) > 21:
        cartas.remove(11)
        cartas.append(1)
        
    return sum(cartas)

def comparar(u_puntaje, s_puntaje): #comparaciones ente usuario y oponente con las cartas de cada uno
    if u_puntaje == s_puntaje:
        return "Empate :c"
    elif s_puntaje == 0:
        return "Perdiste, oponente tiene BlackJack..."
    elif u_puntaje == 0:
        return "Ganaste con BlackJack..."
    elif u_puntaje > 21:
        return "Te pasate. Perdiste---"
    elif s_puntaje > 21:
        return "Oponente se paso. Ganaste..."
    elif u_puntaje > s_puntaje:
        return "Gnanaste !!!"
    else:
        return "Perdiste---"

def jugar():
    print("""
    ┌─────┐  ┌─────┐
    │ A   │  │ K   │
    │  ♠  │  │  ♥  │
    │   A │  │   K │
    └─────┘  └─────┘

     BLACKJACK CASINO
        ♠  ♥  ♦  ♣
""")
    usuario_carta = [] # contenedores para guardad valor de las cartas seleccionadas
    sistema_carta = []
    sistema_puntaje = -1
    juego_terminado = False

    for _ in range(2):
        usuario_carta.append(seleccion_carta())
        sistema_carta.append(seleccion_carta())

    while not juego_terminado:
        usuario_puntaje = calcular_puntaje(usuario_carta) # muestra el calculo de las cartas seleccionadas por el sistema y el usuario y las muestra
        sistema_puntaje = calcular_puntaje(sistema_carta)
        print(f"Tus cartas {usuario_carta} tu puntaje: {usuario_puntaje}")
        print(f"Primera carta del computador: {sistema_carta[0]}")

        if usuario_puntaje == 0 or  sistema_puntaje == 0 or usuario_puntaje > 21: #restriccion si el valor es mayor a 21 se finaliza el juego
            juego_terminado = True
        else:
            seleccion_usuario = input("Escribir 'y' para otra carta o 'n' para pasar: ")
        if seleccion_usuario == "y":
            usuario_carta.append(seleccion_carta())
        else:
            juego_terminado = True

    while sistema_puntaje != 0 and sistema_puntaje < 17:
        sistema_carta.append(seleccion_carta())
        sistema_puntaje = calcular_puntaje(sistema_carta)

    print(f"Tu cartas finales: {usuario_carta}, puntaje final: {usuario_puntaje}")
    print(f"Cartas finales oponente: {sistema_carta}, puntaje final: {sistema_puntaje}")
    print(comparar(usuario_puntaje, sistema_puntaje))


while input("Quieres jugar BlackJack?  -  Escibir 'y' o 'n': ") == "y":
    print("\n"*20)
    jugar()
