# 08 · Ciclos

[Volver al índice](00-Indice.md)

| Qué quieres repetir | Estructura |
| --- | --- |
| Una acción mientras se cumpla una condición | `while` |
| Una acción por cada elemento de una cadena, una colección o un rango | `for` |

## While

La condición se comprueba **antes** de cada vuelta. Si es falsa desde el principio, el bloque se ejecuta cero veces.

```python
contador = 1
while contador <= 3:
    print(contador)
    contador += 1
```

Se imprimen `1`, `2` y `3`, cada uno en una línea. Al subir el contador a `4`, la siguiente comprobación es falsa. Si quitaras el incremento, el contador se quedaría en `1` y el ciclo seguiría imprimiéndolo.

## For

En cada vuelta, la variable del `for` toma el siguiente elemento. En una cadena, cada elemento es un carácter.

```python
for letra in "Hola":
    print(letra, end=" ")
# H o l a
```

`end=" "` hace que cada llamada a `print()` termine con un espacio. Así todas las letras aparecen en la misma línea.

## Range

`range(inicio, fin, paso)` representa una secuencia de enteros. **Incluye el inicio y excluye el fin**. Si solo pasas un argumento, ese argumento es el fin. El inicio predeterminado es 0 y el paso predeterminado es 1.

| Expresión | Valores que recorre el ciclo |
| --- | --- |
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(1, 4)` | 1, 2, 3 |
| `range(0, 10, 2)` | 0, 2, 4, 6, 8 |
| `range(3, 0, -1)` | 3, 2, 1 |

```python
for numero in range(0, 10, 2):
    print(numero)
```

## Break y continue

Imagina que recorres los números del 1 al 9. Para encontrar **el primer par**, sales del ciclo en cuanto aparece.

```python
for numero in range(1, 10):
    if numero % 2 == 0:
        print(numero)
        break
# 2
```

Para mostrar **todos los pares**, puedes saltarte los impares. `continue` omite lo que queda de esa vuelta y el ciclo avanza al siguiente número.

```python
for numero in range(1, 10):
    if numero % 2 == 1:
        continue
    print(numero)
# Se imprimen 2, 4, 6 y 8, uno por línea.
```

---

[← Sección 7](07-Condicionales.md) · [Índice](00-Indice.md) · [Sección 9 →](09-Colecciones.md)
