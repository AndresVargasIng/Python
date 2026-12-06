from art import logo, vs
from game_data import data
import random

def formato_dato(cuenta):
    nombre_cuenta = cuenta["nombre"]
    describ_cuenta = cuenta["descripcion"]
    pais_cuenta = cuenta["pais"]
    return f"{nombre_cuenta}, es {describ_cuenta}, de {pais_cuenta}"

def revision_respuesta(opcion_usuario, a_seguidores, b_seguidores):
    if a_seguidores > b_seguidores:
        return opcion_usuario == "a"
    else: 
        return opcion_usuario == "b"

print(logo)
puntaje = 0
juego_continuar = True
cuenta_b = random.choice(data)

while juego_continuar:
    cuenta_a = cuenta_b
    cuenta_b = random.choice(data)
    if cuenta_a == cuenta_b:
        cuenta_b = random.choice(data)

    print(f"Compara A: {formato_dato(cuenta_a)}.")
    print(vs)
    print(f"Compara B: {formato_dato(cuenta_b)}.")

    adivina = input("Quien tiene mas seguidores? Escribe 'A' o 'B': ").lower()
    
    print("\n"* 20)
    print(logo)

    a_seguidores = cuenta_a["seguidores"]
    b_seguidores = cuenta_b["seguidores"]

    es_correcto = revision_respuesta(adivina, a_seguidores, b_seguidores)

    if es_correcto:
        puntaje += 1
        print(f"Es Correcto!!!  --- Tu puntaje es: {puntaje}")
    else:
        print(f"Es Incorrecto!!! --- Tu puntaje es: {puntaje}")
        juego_continuar = False
