def sumar (valor1, valor2):
    return valor2 + valor1

def restar (valor1, valor2):
    return valor1 - valor2

def multiplicar (valor1, valor2):
    return valor1 * valor2

def dividir (valor1, valor2):
    return valor1 / valor2

while True:
    print("\nCalculadora con funciones")
    print('''\nOperaciones que puedes realizar:
                1. Sumar
                2. Resta
                3. Multiplicacion
                4. Division 
                5. Salir          
          ''')
    opcion = int(input("\nEscoga una opcion: "))
    
    valor1 = int(input("\nDame el valor 1: "))
    valor2 = int(input("\nDame el valor 2: "))
    
    if opcion == 1:
        respuesta = sumar(valor1, valor2)
        print(f"\nEl resultado de la suma es: {respuesta}")
    
    elif opcion == 2:
        respuesta = restar(valor1, valor2)
        print(f"\nEl resultado de la resta es: {respuesta}")
        
    elif opcion == 3:
        respuesta = multiplicar(valor1, valor2)
        print(f"\nEl resultado de la multiplicación es: {respuesta}")
    
    elif opcion == 4:
        if valor2 != 0:
            respuesta = dividir(valor1, valor2)
            print(f"\nEl resultado de la división es: {respuesta}")
        else:
            print("\nNo se puede dividir para 0")
            
    elif opcion == 5:
        break
    
    else:
        print("Opción incorrecta! ")
    
    
    
    
    