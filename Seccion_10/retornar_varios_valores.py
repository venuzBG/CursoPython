# Ejemplo con coordenadas

print("Obtener coordenadas x,y,z")

def obtener_coordenadas():
    
    x,y,z = 10,20,30
    return (x,y,z)

# Llamar la funcion 

resultado = obtener_coordenadas()    

print(resultado)

# Desempaquetado ( unpacking)

x1, y1, z1 = resultado

print(f"Coordenada: x = {x1}, y = {y1}, z= {z1}")

