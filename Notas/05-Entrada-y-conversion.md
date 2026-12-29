# 05 · Entrada, conversión y números aleatorios

[Volver al índice](00-Indice.md)

## Leer con input

`input()` muestra una pregunta, espera a que la persona pulse Enter y entrega lo que escribió como una cadena. Si ingresa `7`, el programa recibe `"7"`. Convierte ese texto antes de hacer cálculos.

```python
entrada = input("¿Cuántos puntos tienes? ")
puntos = int(entrada)
print(puntos + 2)  # Si escribes 7, muestra 9.
```

## Conversiones

| Función | Ejemplo | Resultado |
| --- | --- | --- |
| `int()` | `int("12")` | `12`, un entero |
| `float()` | `float("3.5")` | `3.5`, un número decimal |
| `str()` | `str(12)` | `'12'`, una cadena |
| `bool()` | `bool(0)` y `bool(3)` | `False` y `True` |

`int("3.5")` produce `ValueError` porque el texto contiene un punto decimal. Si esperas decimales en la entrada, utiliza `float()`. Si conviertes después un número decimal a entero, se descarta la fracción hacia cero. Así, `int(-3.9)` vale `-3`.

**¿Por qué `bool("False")` da `True`?** Al convertir texto, Python comprueba si hay algún carácter. Tanto `"False"` como `"0"` tienen contenido. La cadena vacía `""` vale `False`. Para interpretar una respuesta humana, compara el texto con la respuesta esperada.

```python
respuesta = input("¿Continuar? (sí/no) ").strip().lower()
continuar = respuesta in ("sí", "si")
print(continuar)  # Si escribes « SÍ », muestra True.
```

## Números aleatorios

`random.randint(a, b)` elige un entero entre `a` y `b`, **incluidos ambos límites**. Importa el módulo antes de usarlo.

```python
import random

dado = random.randint(1, 6)
print(dado)  # Puede salir 1, 2, 3, 4, 5 o 6.
```

Para separar un nombre y un apellido escritos en una sola entrada, consulta [Asignación en la sección 6](06-Operadores.md#Asignación).

---

[← Sección 4](04-Cadenas.md) · [Índice](00-Indice.md) · [Sección 6 →](06-Operadores.md)
