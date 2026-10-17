print("Argumentos variables")

def superheroe_superpoderes(superheroe, nombre, *args):
    print(f"Superheroe: {superheroe} - {nombre} - {args}")
    
    #Iteremos los superpoderes
    for superpoder in args:
        print(f"\tSuperpoder: {superpoder}")
        
#Llamar la funcion

superheroe_superpoderes("Spiderman", "Peter Parker", "Instinto Aracnido", "Telaraaña")
superheroe_superpoderes("Ironman", "Tony Stark", "Inteligencia ", "Armadura", "Millonario")







