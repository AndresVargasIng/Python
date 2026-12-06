def suma(n1,n2):
    return n1 + n2

def resta(n1,n2):
    return n1 - n2

def multiplicacion(n1,n2):
    return n1*n2

def dividir(n1,n2):
    return n1 / n2

operaciones = {
    "+": suma,
    "-": resta,
    "*": multiplicacion,
    "/": dividir,
}

def calculador():
    acomulada = True
    print("""
╔════════════════════════════╗
║                            ║
║      🧮 CALCULADORA 🧮    ║
║                            ║
╚════════════════════════════╝
""")
    num1 = float(input("cual es el primer numero?:  "))

    while acomulada:
        for simbolo in operaciones:
            print(simbolo)
        selec_operacion= input("Seleccionar una operacion:  ")
        num2 = float(input("cual es el otro numero?:  "))
        respuesta = operaciones[selec_operacion](num1,num2)
        print(f"{num1} {selec_operacion} {num2} = {respuesta}")

        seleccionar = input(f"escribir 'y' para seguir calculando con {respuesta} o 'n' para iniciar nuevas operaciones: ")

        if seleccionar ==  "y":
            num1 = respuesta
        else: 
            acomulada = False
            print("\n"*20)
            calculador()
            
calculador()