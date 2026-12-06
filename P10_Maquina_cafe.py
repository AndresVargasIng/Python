menu = {
    "capuchino": {
        "ingredientes": {
            "agua": 250,
            "leche": 100,
            "cafe": 25,
        },
        "costo": 3.0
    }, 
    "latte": {
        "ingredientes": {
            "agua": 200,
            "leche": 150,
            "cafe": 20,
        },
        "costo": 2.5,
    },
    "expreso": {
        "ingredientes": {
            "agua": 100,
            "leche": 0,
            "cafe": 30,
        },
        "costo": 2.0
    }
}

ganancia = 0
recursos = {
    "agua": 200,
    "leche": 500,
    "cafe": 300,
}


def recursos_suficientes(ingredientes):
    suficiente = True
    for dato in ingredientes:
        if ingredientes[dato] > recursos[dato]:
            print(f"No hay suficiente {dato}, lo siento...")
            suficiente = False
    return suficiente

def proceso_monedas():
    print("Inserte Monedas: ")
    total = int(input("25 centavos?: "))*0.25
    total += int(input("10 centavos?: "))*0.1
    total += int(input("5 centavos?: "))*0.05
    total += int(input("1 centavo?: "))*0.01
    return total
    
def pago_aceptado(monedas_recibidas, costo_bebida):
      if monedas_recibidas >= costo_bebida:
          cambio = round(monedas_recibidas - costo_bebida, 2)
          print(f"su cambio es ${cambio} monedas")
          global ganancia
          ganancia += costo_bebida
          return True
      else:
          print("lo siento falta dinero...")
          return False
    
def hacer_cafe(nombre_bebida, ingredientes_orden):
    for dato in ingredientes_orden:
           recursos[dato] -= ingredientes_orden[dato]
    print(f"Aca esta su {nombre_bebida}")
    
esta_on = True

while True:
    seleccion = input("Que quiere tomar? (Expreso,Latte,Capuchino):").lower()
    if seleccion == "off":
        break
    elif seleccion == "report":
        print(f"agua : {recursos['agua']} ml")
        print(f"leche :{recursos['leche']} ml")
        print(f"cafe : {recursos['cafe']} g")
        print(f"dinero: ${ganancia}")
    else:
        bebida = menu[seleccion]
        if recursos_suficientes(bebida["ingredientes"]):
               pago = proceso_monedas()
               if pago_aceptado(pago, bebida["costo"]):
                   hacer_cafe(seleccion, bebida["ingredientes"])
                   
            
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        