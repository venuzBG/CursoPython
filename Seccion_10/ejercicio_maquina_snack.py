# Ejercicio de maquina

maquina_expendedora = [
    {
        "id": 1,
        "nombre": "Papas",
        "precio": 10
    },
    {
        "id": 2,
        "nombre": "Refresco",
        "precio": 20
    },
    {
        "id": 3,
        "nombre": "Sandwich",
        "precio": 50
    }
]

lista_compras = []


def mostrar_snack():
    print("\nSnack disponibles: ")
    for snack in maquina_expendedora:
        print(f'Id : {snack.get("id")} -> {snack.get("nombre")} - ${snack.get("precio")}')


def buscar_snack_id(id_buscar):
    for snack in maquina_expendedora:
        if snack.get("id") == id_buscar:
            return snack
    return None


def comprar_snack():
    buscar_id = int(input("Elegir el id del snack que desea elegir: "))
    snack_encontrado = buscar_snack_id(buscar_id)
    if snack_encontrado is not None:
        lista_compras.append(snack_encontrado)
        print(f"Snack agregado: {snack_encontrado}")
    else:
        print(f"Snack no encontrado con el id: {buscar_id}")


def mostrar_ticket():
    ticket = "\tTicket de venta"
    total_compra = 0

    for producto in lista_compras:
        ticket += f'\n\t- {producto.get("nombre")} - ${producto.get("precio")}'
        total_compra += producto.get("precio")

    ticket += f'\n\tTotal -> ${total_compra}'
    print(ticket)


# Programa principal
if __name__ == "__main__":
    while True:
        print(f'''Menu:
                        1. Mostrar Snack
                        2. Comprar Snack
                        3. Mostrar Ticket
                        4. Salir
              ''')

        opcion = int(input("Ingrese la opcion: "))
        if opcion == 1:
            mostrar_snack()
        elif opcion == 2:
            comprar_snack()
        elif opcion == 3:
            mostrar_ticket()
        elif opcion == 4:
            print("Hasta pronto")
            break
        else:
            print("Opcion invalida")
