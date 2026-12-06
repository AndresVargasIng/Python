import random
piedra = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

papel = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

tijera = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
simbolos =  [piedra, papel, tijera] # valores de lista [0,1,2]

Usuario = int(input("que escoge? 1 piedra, 2 papel y 3 tijera \n"))-1
if Usuario >= 0 and Usuario <= 2:
    print(simbolos[Usuario])

Computador = random.randint(0,2)
print("El sistema selecciono:")
print(simbolos[Computador])

if Usuario > 2 or Usuario < 0: #validacion que no pase del rango de numeros
    print("Numero invalido") 
elif Usuario == 0 and Computador == 2: # Usuario gana / limite rango usuario
    print("gano")
elif Computador == 0 and Usuario == 2: # Usuario pierde / limite rango computador
    print("perdio")
elif Computador > Usuario: 
    print("perdio")
elif Usuario > Computador:
    print("gano")
elif Computador == Usuario:
    print("empate")