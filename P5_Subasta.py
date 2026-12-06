
def encontrar_max_oferta(diccionario_ofertas): #funcoon para encontrar oferta maxima
    winner = ""
    oferta_mayor = 0
    max(diccionario_ofertas)
    for oferta in diccionario_ofertas: 
        cantidad_oferta = diccionario_ofertas[oferta]
        if cantidad_oferta > oferta_mayor: # condicional de si es mayor una con otra se iguala
            oferta_mayor = cantidad_oferta
            winner = oferta # se pasa el valor maximo de oferta a ganador
    
    print(f"el ganador es {winner} con la oferta de {oferta_mayor}.")

ofertas = {} # diccionario que guarda datos de ofertas
si_ofertas = True
while si_ofertas: #bucle para repetir informacion si es requerida de los datos de oferta 
    nombre = input("Cual es su nombre? : ")
    precio = int(input("Cual es el precio? : $"))
    ofertas[nombre] = precio
    pregunta_continuar = input("hay alguna otra oferta? escribir si o no: \n").lower()
    # validaciones se el usuario requiere digitar una oferta o no
    if pregunta_continuar == "no": 
        si_ofertas = False
        encontrar_max_oferta(ofertas)
    elif pregunta_continuar == "si":
        print("\n "*20) #imprime espacios requerios osea 20 despues de validar
        
        
    


