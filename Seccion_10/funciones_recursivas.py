print("Funciones recursivas")

def funcion_recursiva(numero):
    #Caso base
    if numero == 1:
        print(numero, end = " ") #1
    else: #Caso recursivo
        funcion_recursiva(numero - 1)
        print(numero, end = " ")


# programa principal

funcion_recursiva(5)