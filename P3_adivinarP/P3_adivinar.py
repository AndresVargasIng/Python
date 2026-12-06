import random
import Aleatorias # importar otro archivo externo

etapas = [
    """
     +---+
     |   |
     O   |
    /|\  | 
    / \  |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\  |
    /    |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\  |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """
]

escoger_palabra = random.choice(Aleatorias.lista_palabras) # añandir archivo externo con variable para utilizar

# colocar espacios para adivinar cada letra que se pareca al tamaño de la palabra seleccionada 
espacio = ""
letras = len(escoger_palabra) # identificar cuantas letras hay en la palabra
for lugar in range(letras): # generar espacios segun la cantidad de letras
    espacio += "_"
print(espacio) # mostrar espacios generados

# generar bucle while para colocar mas letras y formar la palabra
fin_juego = False
letras_correctas = []# crear lista para guardar letras

vidas = 6

# mientras no sea falso recorrer este bloque de codigo 
while not fin_juego :  
    adivinar = input("adivina la letra: ").lower()
    
#colocar letra escogida en los espacios correctos generados
    seleccion = ""
    for palabra in escoger_palabra:
        if palabra == adivinar: # si letra de la palabra seleccionada es igual a letra seleccionada 
            seleccion += palabra # añadir letra a dato generado
            letras_correctas.append(adivinar) # añadir a la lista la palabra seleccionada
        elif palabra in letras_correctas: # validacion de que la letra seleccionada se añadio a la lista 
            seleccion += palabra # añadir letra a dato generado
        else: 
            seleccion += "_"
    print(seleccion)
    
    if adivinar not in escoger_palabra:  
        vidas -= 1
        print(etapas[vidas])
        if vidas == 0:
            fin_juego = True
            print("Ha perdido.")
            print(f"la palabra era: {escoger_palabra}")
    
    # cuando se termine el juego
    if "_" not in seleccion: # si espcio en blanco no aparece (porque ocupa letras)
        fin_juego = True
        print("Gano")
        
    
    
    