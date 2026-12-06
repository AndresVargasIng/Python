alfabeto = ['a','b','c','d','e','f','g','h','i','j','k','l','m','ñ','o','p','q','r','s','t','u','v','w','x','y','z']
texto = input("escribir 'decode' para encriptar: \n").lower()
numero = int(input("escribir el numero: \n"))

def encriptado(texto_original, numero_cantidad):
    texto_cifrado = ""
    for letra in texto_original:
        posicion_numero = alfabeto.index(letra) + numero_cantidad
        texto_cifrado += alfabeto[posicion_numero]
    
    print(f"resultado: {texto_cifrado}")

encriptado(texto_original = texto, numero_cantidad = nu)