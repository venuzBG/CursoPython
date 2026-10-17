print("Imprimir detalles de una persona usando kwargs")

def imprimir_detalle_persona(**kwargs):
    print("\nvalores recibidos")
    for llave, valor in kwargs.items():
        print(f"{llave} : {valor}")
    

# Llamar la funcion

imprimir_detalle_persona(nombre = "Karla", edad = 30, ciudad = "Mexico")    
    
    
    