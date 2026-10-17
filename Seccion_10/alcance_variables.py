print("Alcance de variables")

#Variable global

contador_global = 0

def incremento_contador():
    # Declaracion de variable local
    contador_local = 0
    
    # Usar la variable global
    global contador_global
    
    # Incremento varibale global
    contador_global += 1
    
    # Incremento variable local
    contador_local += 1
    
    # Imprimimos ambos contadores
    print(f"Contador local: {contador_local}")
    print(f"Contador global: {contador_global}")
    

incremento_contador()
incremento_contador()
incremento_contador()

# Terminado del programa

print(f"Valor variable global: {contador_global}")    
    