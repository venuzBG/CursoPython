print("Argumentos por nombre de una funcion")

def imprimir_persona(nombre,apellido='',edad = 0):
    print(f"Persona: nombre = {nombre}, apellido = {apellido}, edad = {edad}")
    
# Primero mandamos a llamar la funcion pasando los argumentos  de mnera posicional

imprimir_persona("Ricardo", 'Quintana', 32)

# Llamar la funcion usando argumentos por nombre

imprimir_persona(nombre = 'Carlos', apellido='Andrade', edad = 28)

# Llamar la funcion usando los argumentos por nombre, pero intercambiando el orden

imprimir_persona(edad=28, apellido='Andrade',nombre="Jose")

# Argumentos por defult

imprimir_persona(nombre='Carlos')
imprimir_persona(nombre='Carlos', apellido='Rojas')


