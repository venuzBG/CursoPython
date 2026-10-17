# Solucion

inventario = [
    {
        "id" : 1,
        "nombre" : "Zpatos",
        "precio" : 20,
        "cantidad" : "20"
    },
    {
        "id" : 2,
        "nombre" : "Camisas",
        "precio" : 10,
        "cantidad" : "11"
    }
]
  
# Funcion para mostrar inventario

def mostrar_inventario():
    print("Inventario Almacen")
    for producto in inventario:
        print(f"Id : {producto.get("id")}, nombre : {producto.get("nombre")}, "
              f"precio : {producto.get("precio")}, cantidad : {producto.get("cantidad")}")
   
def agregar_producto():
    # pass sirve para definir mi funcion hasta que agregue algo
    print("Agregar un id de producto: ")
    id = int(input("Id : "))
    nombre = input("Nombre: ")
    precio = float(input("Precio : " ))
    cantidad = int(input("Cantidad : "))        

    nuevo_producto = {"id" : id, "nombre": nombre, "precio" : precio, "cantidad": cantidad}
    inventario.append(nuevo_producto)
    print("Producto agregado al inventario")
    
    
def buscar_producto_id():
    # pass
    print("Buscar producto por id")
    id_buscar = int(input("Ingresa el id a buscar: "))
    for producto in inventario:
        if producto.get("id") == id_buscar:
            print("\nInformacion del producto encontrado: ")
            print(f"Id : {producto.get("id")}, nombre : {producto.get("nombre")}, "
                  f"precio : {producto.get("precio")}, cantidad : {producto.get("cantidad")}")  
            return
    print("\nProducto no encontrado")
    
# Programa principal
if __name__ == "__main__" :
    while True:
        print(f'''\n Menu:
                1. Mostrar inventario
                2. Agregar producto
                3. Buscar producto
                4. Salir
              
              ''')  
        
        opcion = int(input("Ingrese la opcion (1-4): "))      
        if opcion == 1:
            mostrar_inventario()
        
        elif opcion == 2:
            agregar_producto()
        
        elif opcion == 3:
            buscar_producto_id()  
            
        elif opcion == 4:
            print("Hasta luego")
            break
        else: 
            print("Opcion invalida...")  
    