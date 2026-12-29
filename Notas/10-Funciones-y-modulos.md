# 10 · Funciones y módulos

[Volver al índice](00-Indice.md)

[Parámetros](#Parámetros) · [Retorno](#Retorno) · [Alcance](#Alcance) · [Argumentos variables](#Argumentos) · [Módulos](#Módulos) · [Recursividad](#Recursividad)

## Parámetros

Una función reúne instrucciones bajo un nombre para que puedas reutilizarlas. Se define con `def`. Los **parámetros** son los nombres que aparecen en la definición. Los **argumentos** son los valores que entregas en cada llamada.

```python
def sumar(a: int, b: int) -> int:
    return a + b

resultado = sumar(5, 3)
print(resultado)  # 8
```

Cuando llamas a `sumar(5, 3)`, el parámetro `a` recibe `5` y `b` recibe `3`. La anotación `a: int` indica el tipo esperado y `-> int` indica el tipo de retorno esperado. Sirven como guía para quien lee el código y para las herramientas de análisis. Por sí solas, las anotaciones no validan los tipos al ejecutar la función.

### Argumentos por nombre y valores predeterminados

```python
def presentar(nombre, ciudad="Quito"):
    return f"{nombre} vive en {ciudad}."

print(presentar("Ana"))                        # Ana vive en Quito.
print(presentar(ciudad="Loja", nombre="Luis"))  # Luis vive en Loja.
```

En la primera llamada se usa el valor predeterminado de `ciudad`. En la segunda, los nombres identifican a los parámetros, así que puedes escribirlos en otro orden.

## Retorno

`return` termina la llamada y entrega un valor a quien la hizo. `print()` muestra algo en pantalla. Mira qué se imprime y qué queda guardado al ejecutar este ejemplo.

```python
def mostrar_suma(a, b):
    print(a + b)

def calcular_suma(a, b):
    return a + b

primero = mostrar_suma(2, 3)   # Muestra 5 en este momento
segundo = calcular_suma(2, 3)  # Guarda 5
print(primero)                 # None
print(segundo * 2)             # 10
```

Si la ejecución llega al final de una función, o encuentra `return` sin un valor, la llamada devuelve `None`.

**¿Qué significa `return 0`?** La función devuelve el entero `0`. Su significado depende del problema. Por ejemplo, al contar aciertos representa cero respuestas correctas. Si quieres expresar si se cumple un requisito, puedes devolver directamente una comparación como `return edad >= 18`, que produce `True` o `False`.

### Devolver varios valores

La coma de `return nombre, apellido` agrupa ambos datos en una tupla. Puedes guardar esa tupla o [desempaquetar sus elementos](09-Colecciones.md#Tuplas) en dos variables.

```python
def obtener_nombre_completo():
    return "Sandra", "Jiménez"

persona = obtener_nombre_completo()
nombre, apellido = persona
print(apellido)  # Jiménez
```

## Alcance

Los parámetros y los nombres creados dentro de una función suelen ser **locales** a esa llamada. Fuera de la función, puedes acceder al objeto devuelto a través del nombre donde lo guardaste.

```python
def crear_saludo(nombre):
    mensaje = f"Hola, {nombre}"
    return mensaje

saludo = crear_saludo("Ana")
print(saludo)  # Hola, Ana
```

Aquí `mensaje` es local y `saludo` pertenece al código que hizo la llamada. Aunque el nombre local salga de alcance, la cadena sigue disponible porque `saludo` mantiene una referencia a ella.

## Argumentos

Usa `*args` y `**kwargs` cuando el número de argumentos puede variar. El asterisco o los dos asteriscos determinan cómo se agrupan. Los nombres `args` y `kwargs` se utilizan por convención.

| Forma en la definición | Qué recibe | Ejemplo de llamada |
| --- | --- | --- |
| `*args` | Una tupla con los argumentos posicionales adicionales | `sumar_numeros(2, 4, 6)` |
| `**kwargs` | Un diccionario con los argumentos por nombre adicionales | `mostrar_datos(nombre="Ana", edad=25)` |

```python
def sumar_numeros(*args):
    return sum(args)

def mostrar_datos(**kwargs):
    for clave, valor in kwargs.items():
        print(clave, valor)

print(sumar_numeros(2, 4, 6))   # 12
mostrar_datos(nombre="Ana", edad=25)
# nombre Ana
# edad 25
```

## Módulos

Un archivo `.py` puede funcionar como módulo y reunir funciones para importarlas desde otro archivo. Para probar este ejemplo, coloca los dos archivos en la misma carpeta.

**Archivo 1 · `modulos_funcion.py`**

```python
def sumar(a, b):
    return a + b

if __name__ == "__main__":
    print(sumar(8, 7))  # 15
```

**Archivo 2 · `principal.py`**

```python
from modulos_funcion import sumar

print(sumar(2, 3))  # 5
```

| Qué ejecutas | Qué sucede | Salida |
| --- | --- | --- |
| `python modulos_funcion.py` | En ese archivo, `__name__` vale `"__main__"` y se ejecuta la prueba. | `15` |
| `python principal.py` | Al importarlo, `__name__` dentro del módulo vale `"modulos_funcion"`. Se define `sumar` y se omite la prueba. | `5` |

También puedes escribir `import modulos_funcion` y llamar a `modulos_funcion.sumar(2, 3)`. Ambas formas reutilizan la función.

## Recursividad

Una función recursiva se llama a sí misma. El **caso base** detiene las llamadas. El **paso recursivo** reduce el problema para acercarlo al caso base. El factorial de un entero mayor o igual a cero permite ver las dos partes.

```python
def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("El factorial requiere un entero no negativo")
    if n == 0:
        return 1                      # Caso base
    return n * factorial(n - 1)        # Paso recursivo

print(factorial(5))  # 120
```

Para seguirlo a mano, prueba con `factorial(3)`. Las llamadas bajan de `3` a `2`, `1` y `0`. Una vez que `factorial(0)` devuelve `1`, los resultados regresan en sentido inverso.

| Llamada que termina | Cálculo | Devuelve |
| --- | --- | --- |
| `factorial(0)` | Caso base | 1 |
| `factorial(1)` | 1 × 1 | 1 |
| `factorial(2)` | 2 × 1 | 2 |
| `factorial(3)` | 3 × 2 | 6 |

Cada llamada queda pendiente hasta recibir la respuesta de la siguiente. Una recursión demasiado profunda puede producir `RecursionError`. Para muchas repeticiones simples también puedes usar un [ciclo](08-Ciclos.md).

---

[← Sección 9](09-Colecciones.md) · [Índice](00-Indice.md)
