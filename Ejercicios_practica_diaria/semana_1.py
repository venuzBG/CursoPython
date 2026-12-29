# Ejercicio D

def fraccion_binarria(bits):
    resultado = 0
    for posicion, bit in enumerate(bits, start=1):
        if bit == 1:
            resultado += 1 / (2 ** posicion)
    return resultado

lista_bits = []
numero_bits = int(input("Ingrese cuantos bits son: "))
for i in range(numero_bits):
    bit = int(input("Bit a ingresar: "))
    lista_bits.append(bit)
    
print(fraccion_binarria(lista_bits))
