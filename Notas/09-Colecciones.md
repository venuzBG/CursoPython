# 09 · Colecciones

[Volver al índice](00-Indice.md)

| Colección | Ejemplo | Cuándo elegirla |
| --- | --- | --- |
| [Lista](#Listas) · `list` | `["pera", "uva", "pera"]` | Importan el orden y las posiciones, y necesitas modificar los elementos. |
| [Tupla](#Tuplas) · `tuple` | `(3, 8)` | Quieres mantener juntos varios valores en posiciones fijas. |
| [Conjunto](#Conjuntos) · `set` | `{"pera", "uva"}` | Quieres eliminar duplicados o comprobar pertenencia. |
| [Diccionario](#Diccionarios) · `dict` | `{"nombre": "Ana", "edad": 25}` | Quieres buscar o actualizar un dato por su clave. |

## Listas

Una lista conserva el orden, admite duplicados y puede contener distintos tipos, incluso otras listas. El primer índice es `0` y el último se puede escribir como `-1`.

| Operación | Cómo se escribe | Qué ocurre |
| --- | --- | --- |
| Cambiar un elemento | `frutas[1] = "pera"` | Reemplaza el valor de una posición existente. |
| Añadir al final | `frutas.append("uva")` | Añade un solo elemento. |
| Insertar | `frutas.insert(1, "kiwi")` | Coloca el elemento en la posición indicada y desplaza los siguientes. |
| Reemplazar un tramo | `numeros[1:3] = [20]` | Sustituye los índices 1 y 2. La longitud puede cambiar. |
| Quitar por valor | `frutas.remove("pera")` | Elimina la primera coincidencia. |
| Quitar y guardar por índice | `fruta = frutas.pop(1)` | Devuelve el elemento eliminado. `pop()` elige el último. |
| Borrar por índice o corte | `del frutas[0]` o `del frutas[:2]` | Elimina esa posición o ese tramo. |
| Vaciar | `frutas.clear()` | La lista queda vacía. |

```python
frutas = ["manzana", "pera", "uva"]
retirada = frutas.pop(1)
print(retirada)  # pera
print(frutas)    # ['manzana', 'uva']

frutas[-1] = "mango"
frutas.append("kiwi")
print(frutas)    # ['manzana', 'mango', 'kiwi']
```

Un índice fuera de la lista, como `frutas[20]` en este ejemplo, produce `IndexError`. Al usar `remove()` con un valor ausente, se obtiene `ValueError`. Los métodos que solo modifican una lista, como `append()`, devuelven `None`. Para añadir una fruta basta con escribir `frutas.append("pera")`.

**¿Qué pasa si el corte y el reemplazo tienen distinto tamaño?** El corte `[1:3]` abarca dos posiciones. Al reemplazarlas por un solo valor, la lista queda con un elemento menos.

```python
numeros = [1, 2, 3, 4, 5]
numeros[1:3] = [200]
print(numeros)  # [1, 200, 4, 5]
```

## Tuplas

Una tupla conserva el orden y admite duplicados. Una vez creada, sus posiciones quedan fijas. Se puede escribir con paréntesis o usando solo comas. Para una tupla de un único elemento, **la coma es indispensable**.

```python
persona = "Ana", 25
nombre, edad = persona    # Desempaqueta las dos posiciones
print(nombre, edad)       # Ana 25
print(type((10,)))        # <class 'tuple'>
print(type((10)))         # <class 'int'>
```

Una tupla puede contener una lista. En ese caso es posible modificar esa lista interna, aunque la posición de la tupla siga apuntando a la misma lista.

## Conjuntos

Un conjunto guarda elementos únicos y carece de índices de posición. Se escribe con llaves cuando tiene elementos. Para crear uno vacío utiliza `set()`, porque `{}` crea un diccionario.

```python
frutas = {"manzana", "pera", "manzana"}
print(len(frutas))        # 2
print("pera" in frutas)   # True
```

Si `a = {1, 2, 3}` y `b = {3, 4, 5}`, puedes comparar sus elementos así. El orden en que se muestran los resultados puede variar.

| Operación | Expresión | Elementos del resultado |
| --- | --- | --- |
| Unión | `a.union(b)` o `a \| b` | 1, 2, 3, 4, 5 |
| Intersección | `a & b` | 3 |
| Diferencia | `a - b` | 1, 2 |

## Diccionarios

Un diccionario asocia **claves únicas** con valores y conserva el orden de inserción en Python 3.7 y posteriores. Utiliza la clave para recuperar el dato. Los valores pueden repetirse.

```python
persona = {"nombre": "Ana", "edad": 25}
print(persona["nombre"])                   # Ana
print(persona.get("ciudad"))               # None
print(persona.get("ciudad", "Sin dato"))   # Sin dato

persona["edad"] = 26            # Actualiza una clave existente
persona["ciudad"] = "Quito"     # Añade una clave nueva
for clave, valor in persona.items():
    print(clave, valor)
# nombre Ana
# edad 26
# ciudad Quito
```

| Quieres… | Usa |
| --- | --- |
| Leer una clave obligatoria | `persona["nombre"]`. Si falta, Python genera `KeyError`. |
| Leer una clave opcional | `persona.get("ciudad", "Sin dato")`. El valor alternativo se usa si falta la clave. |
| Comprobar si existe una clave | `"edad" in persona` |
| Recorrer claves | `for clave in persona:` o `for clave in persona.keys():` |
| Recorrer valores | `for valor in persona.values():` |
| Recorrer pares | `for clave, valor in persona.items():` |
| Eliminar una clave | `del persona["ciudad"]` |
| Eliminar y guardar su valor | `edad = persona.pop("edad")` |

---

[← Sección 8](08-Ciclos.md) · [Índice](00-Indice.md) · [Sección 10 →](10-Funciones-y-modulos.md)
