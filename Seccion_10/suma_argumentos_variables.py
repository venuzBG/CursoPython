print  ("Suma de argumentos variables")

#Funcion sumar  que acepta argumentos variables

def sumar(*args):
    total = 0
    for numero in args:
        total += numero
    
    return total

resultado = sumar(1,2,3,4,5,6)

print (f"Resultado de suma: {resultado}")


# 
print("Funcion par")

#Funcion para saber si un numero es par
def es_par(numero):
    if numero % 2 == 0:
        return True 
    else:
        return False
    
# LLamar la funcio 

if __name__ == "__main__":
    numero = int(input('Proporciona un valor numerico: '))
    print(f"Numero es par ? {es_par(numero)} ")


