print("Argumentos de varibales en forma de dic")

def superheroe_superpoderes(nombre, *args, **kwargs):
    print(f"Superheroe: {nombre} - {args} - Mas info: {kwargs}")
    

#Llamar la funcion

superheroe_superpoderes("Spiderman", "Instinto Aracnido", edad = 17, empresa = "Marvel")

