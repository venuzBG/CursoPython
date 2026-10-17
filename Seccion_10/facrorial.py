print("Factorial del numero 5")

# definimos la funcion factorial recursiva

def factorial_recursiva(numero):
    # Caso base, factorial 0! = 1, 1! = 1
    if numero == 0 or numero == 1:
        print(f"Resultado del factorial parcial {numero} es: 1")
        return 1
    
    else: # Caso recursivo
        factorial_parcial = numero * factorial_recursiva(numero-1)
        print(f"Resultado factorial parcial {numero} es : {factorial_parcial}")
        return factorial_parcial
    
numero = 5    
resultado = factorial_recursiva(numero)

print(f"El factorial de {numero} es: {resultado}")


#Reto de recursividad 

def potencia_numero(exponente, base):
    if exponente == 0:
        # print(f"Resultado paracial cuando la exponente es 0 es : 1")
        return 1       
    else:
        # Resultado_parcial = base * potencia_numero(exponente-1, base)
        # print(f"Resultado parcial cuando la exponente es {exponente + 1} es : {Resultado_parcial}")
        # return Resultado_parcial
        return base * potencia_numero(exponente-1, base)
    
print(f"Resultado cuando la petencia es 4 y la base 5: {potencia_numero(4,5)}")
print(f"Resultado cuando la petencia es 5 y la base 4: {potencia_numero(5,4)}")




