from random import randint

nivel_facil_intentos = 10
nivel_dificil_intentos = 5

turnos = 0

# Evaluar numero seleccionado por el usuario si es correcto o no.
def rev_respuesta(u_dato, r_actual, turnos):
    if u_dato > r_actual:
        print("Muy alto...")
        return turnos - 1
    elif u_dato < r_actual:
        print("Muy bajo...")
        return turnos - 1
    else:
        print(f"Correcto!! El numero es: {r_actual}")

# Funcion para evaluar que dificultad escoje el usuario.
def dificultad():
        nivel = input("Escojer dificultad. escribe 'facil' o 'dificil': ")
        if nivel == "facil":
            return nivel_facil_intentos
        else:
            return nivel_dificil_intentos        
        
        
def juego():      
# Inicio, reglas con ramdom para escoger numero.
    print("""
╔══════════════════════╗
║   ADIVINA EL NÚMERO  ║
╚══════════════════════╝
""")
    print("Adivina un numero del 1 al 100")
    respuesta = randint(1,100)
    print(f"La respuesta correcta es {respuesta}")

    turnos = dificultad()

    adivinar = 0
    while adivinar != respuesta:
        print(f"tu tienes {turnos} intentos para adivinar el numero...")
# pedir a usuario que adivine el numero.
        adivinar = int(input("Te toca Adivinar, coloca un numero: "))
        turnos = rev_respuesta(adivinar, respuesta, turnos)
        if turnos == 0:
            print("No hay mas intentos, perdiste bro...")
            return
        elif adivinar != respuesta:
            print("Adivina de nuevo.")
    
juego()