import random
letras = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j","k", "l", "m", "n", "o", "p", "q", "r", "s", "t","u", "v", "w", "x", "y", "z"]
numeros = ["0", "1", "2", "3", "4","5", "6", "7", "8", "9"]
simbolos = ["!", "*","(", ")", "-", "_", "=", "+"]

print("Generador de Contraseña.")
n_letras = int(input("Cuantas letras quiere en su contraseña?\n"))
n_numeros = int(input("Cuantos numeros?\n"))
n_simbolos = int(input("Cuantos simbolos?\n"))

#seleccionar letras, numeros y simbolos aleatoriamente / muestra en orden 
contraseña = [] # lista creada que guarda contraseña

for caracter in range(0, n_letras):
    contraseña.append(random.choice(letras))# dependiendo la cantidad seleccionada aleatoriamente(random.choice) añadir(append) a la lista creada.  

for caracter in range(0, n_numeros):
    contraseña.append(random.choice(numeros)) 
    
for caracter in range(0, n_simbolos):
    contraseña.append(random.choice(simbolos))

random.shuffle(contraseña) # modifica ORDEN de lista aleatoriamente en el mismo espacio

# volver lista creada a string para mostrar contraseña
contraseña_final = "" #dato creado String
for caracter in contraseña: # cada dato de la lista (contraseña) 
    contraseña_final += caracter # añadirlo al dato creado
    
print(f"Su contraseña es:  {contraseña_final}") # ejecucion final
