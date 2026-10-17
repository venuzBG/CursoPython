print("Regresar una tupla de la valores desde una funcion")

#Definicion de la funcion

def persona_mayuscula(nombre, apellido, edad):
    print(f"Este valor regresa varios valores(tupla)")
    return nombre.upper(), apellido.upper(), edad 


nombre, apellido, edad = persona_mayuscula("Sandra", "Jimenez", 42)

print(f"Resultados Persona: Nombre = {nombre}, Apellido = {apellido}, edad = {edad}")












