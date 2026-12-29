# 03 · Variables y tipos de datos

[Volver al índice](00-Indice.md)

## Asignación y memoria

Una variable es un **nombre que hace referencia a un objeto**. Al escribir `ciudad = "Quito"`, Python asocia el nombre `ciudad` con esa cadena. ¿Qué pasa si otro nombre apunta al mismo objeto y luego cambias `ciudad`?

```python
ciudad = "Quito"
destino = ciudad
ciudad = "Cuenca"

print(ciudad)   # Cuenca
print(destino)  # Quito
```

En la segunda línea, ambos nombres se refieren a la misma cadena. En la tercera, solo cambia el objeto al que apunta `ciudad`. La cadena `"Quito"` sigue disponible a través de `destino`.

`id(objeto)` devuelve un identificador que permanece estable mientras ese objeto existe. Puedes mostrarlo en hexadecimal con `hex(id(destino))`. El prefijo `0x` indica la base 16. Al reasignar un nombre, su nuevo objeto puede tener otro identificador.

## Tipos básicos

Python tiene tipado dinámico. Puedes asignar un valor sin declarar su tipo y consultar el tipo del objeto con `type()`.

| Tipo | Ejemplo | Cuándo usarlo |
| --- | --- | --- |
| `int` | `24` | Para contar elementos o representar cantidades enteras. |
| `float` | `2.75` | Para medidas y cálculos con decimales. En el código se escribe el punto decimal. |
| `str` | `"0042"` | Para texto e identificadores donde importan los ceros iniciales. |
| `bool` | `True`, `False` | Para expresar si se cumple una condición. |
| `NoneType` | `None` | Para representar la ausencia de un valor, por ejemplo, una nota pendiente. |

```python
codigo = "0042"
cantidad = 42
print(codigo + "1")    # 00421
print(cantidad + 1)    # 43
print(type(codigo))    # <class 'str'>
```

## Nombres y constantes

Usa **snake_case** para variables de varias palabras, como `numero_de_intentos`. Elige un nombre que describa qué almacena. Puedes incluir dígitos después del primer carácter, como en `nota_2`. Python distingue mayúsculas y minúsculas.

Para un valor que debería mantenerse fijo, la convención es escribir el nombre en mayúsculas. Python permite reasignarlo, así que respetar la constante depende de quien escribe el programa.

```python
MAXIMO_INTENTOS = 3
intentos_usados = 1
print(MAXIMO_INTENTOS - intentos_usados)  # 2
```

---

[Índice](00-Indice.md) · [Sección 4 →](04-Cadenas.md)
