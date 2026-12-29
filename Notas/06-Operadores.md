# 06 · Operadores

[Volver al índice](00-Indice.md)

## Aritmética

| Operación | Ejemplo | Resultado |
| --- | --- | --- |
| Suma y resta | `7 + 2`, `7 - 2` | `9`, `5` |
| Multiplicación | `7 * 2` | `14` |
| División | `7 / 2` | `3.5` |
| División con redondeo hacia abajo | `7 // 2`, `-7 // 2` | `3`, `-4` |
| Residuo o módulo | `7 % 2` | `1` |
| Potencia | `2 ** 3` | `8` |

Una aplicación de `%` es reconocer números pares. Si `numero % 2 == 0`, al dividir entre dos no sobra ninguna unidad.

## Asignación

```python
puntos = 10                       # Asignación simple
nombre, ciudad = "Ana", "Quito"    # Asignación múltiple
intentos = aciertos = 0           # Asignación encadenada
aciertos += 1                     # Para este entero equivale a aciertos = aciertos + 1
print(intentos, aciertos)          # 0 1
```

También existen `-=`, `*=`, `/=`, `//=`, `%=` y `**=`. En una asignación encadenada, todos los nombres reciben el mismo objeto. Con listas, `a = b = []` hace que los cambios en esa lista sean visibles desde ambos nombres.

Para asignar dos partes de una entrada a dos variables, usa `split()`. Sin argumentos, agrupa espacios en blanco consecutivos. Si eliges `split(",")`, cada coma marca una separación.

```python
nombre, apellido = input("Escribe un nombre y un apellido: ").split()
print(apellido, nombre)  # Con «Ana Mora», muestra Mora Ana.
```

Este ejemplo espera exactamente dos partes. Una entrada como `"Ana María Mora"` produce tres y el desempaquetado genera `ValueError`.

## Comparación y lógica

| Pregunta | Operadores | Ejemplo |
| --- | --- | --- |
| ¿Son iguales o distintos? | `==`, `!=` | `5 != 3` da `True` |
| ¿Cuál es menor o mayor? | `<`, `<=`, `>`, `>=` | `5 <= 5` da `True` |
| ¿Se cumplen las dos condiciones? | `and` | `True and False` da `False` |
| ¿Se cumple al menos una? | `or` | `False or True` da `True` |
| ¿Se invierte la condición? | `not` | `not True` da `False` |

`=` asigna y `==` compara. Puedes encadenar comparaciones y escribir `0 <= nota <= 10` para comprobar que una nota está dentro del intervalo.

## Identidad y pertenencia

`is` comprueba si dos referencias apuntan al **mismo objeto**. `==` compara sus valores. Con `in` puedes comprobar si un elemento aparece en una colección o si una cadena contiene una subcadena. Las formas inversas son `is not` y `not in`.

```python
grupo = ["Ana", "Luis"]
copia = ["Ana", "Luis"]
alias = grupo

print(grupo == copia)    # True
print(grupo is copia)    # False
print(grupo is alias)    # True
print("Ana" in grupo)    # True
```

## Precedencia

Dentro de una expresión como las del curso, los paréntesis permiten elegir qué calcular primero. En la aritmética habitual, las potencias preceden a las multiplicaciones y divisiones, y estas preceden a las sumas y restas. Después vienen las comparaciones y, en orden, `not`, `and` y `or`.

```python
print(5 + 3 * 2 ** 2)    # 17
print((5 + 3) * 2 ** 2)  # 32
print(-2 ** 2)           # -4, equivale a -(2 ** 2)
print((-2) ** 2)         # 4
```

En `resultado = 5 + 3 * 2`, Python evalúa la expresión de la derecha y luego asigna el valor `11` al nombre `resultado`.

---

[← Sección 5](05-Entrada-y-conversion.md) · [Índice](00-Indice.md) · [Sección 7 →](07-Condicionales.md)
