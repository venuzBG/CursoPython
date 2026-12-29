# 04 · Cadenas de texto

[Volver al índice](00-Indice.md)

## Índices y cortes

Una cadena (`str`) es una secuencia de caracteres entre comillas simples o dobles. Los espacios también ocupan una posición. En `"Hola mundo"`, el espacio entre las palabras tiene índice `4`.

| Índice | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Carácter | H | o | l | a | espacio | m | u | n | d | o |

```python
texto = "Hola mundo"
print(len(texto))    # 10
print(texto[0])      # H
print(texto[-1])     # o
print(texto[5:10])   # mundo
print(texto[:4])     # Hola
```

El último índice positivo de una cadena con contenido es `len(texto) - 1`. Un corte `texto[inicio:fin]` incluye el inicio y se detiene **antes** del fin. Por eso `texto[:4]` toma las posiciones 0, 1, 2 y 3.

## Inmutabilidad

Cada cadena conserva sus caracteres. Para cambiar el texto, puedes construir una nueva cadena y guardarla en una variable.

```python
saludo = "Hola mundo"
nuevo_saludo = saludo.replace("mundo", "Ana")
print(nuevo_saludo)  # Hola Ana
print(saludo)        # Hola mundo
```

## Caracteres especiales

| Secuencia | Qué representa dentro de una cadena |
| --- | --- |
| `\n` | Salto de línea |
| `\t` | Tabulación horizontal |
| `\'` | Comilla simple |
| `\"` | Comilla doble |
| `\\` | Una barra invertida |

```python
print("Nombre\tNota\nAna\t9")
# Nombre  Nota
# Ana     9
```

## Unir y dar formato

| Operación | Ejemplo | Resultado |
| --- | --- | --- |
| Concatenar con `+` | `"Hola, " + "Ana"` | `'Hola, Ana'` |
| Unir varias cadenas con un separador | `" / ".join(["Quito", "Loja"])` | `'Quito / Loja'` |
| Insertar un valor con `format()` | `"Hola, {}".format("Ana")` | `'Hola, Ana'` |

En una **f-string**, escribe una `f` antes de las comillas y coloca las variables o expresiones entre llaves. El formato `:.2f` muestra dos decimales.

```python
nombre = "Ana"
promedio = 8.5
print(f"{nombre} obtuvo {promedio:.2f} puntos.")  # Ana obtuvo 8.50 puntos.
```

## Métodos de cadenas

| Si quieres… | Usa | Resultado |
| --- | --- | --- |
| Pasar a mayúsculas o minúsculas | `"Hola".upper()` o `"Hola".lower()` | `'HOLA'` o `'hola'` |
| Quitar espacios de los extremos | `"  Ana María  ".strip()` | `'Ana María'` |
| Encontrar dónde empieza un texto | `"Hola mundo".find("mundo")` | `5` |
| Buscar un texto ausente | `"Hola mundo".find("sol")` | `-1` |
| Sustituir una parte | `"Hola mundo".replace("mundo", "Ana")` | `'Hola Ana'` |
| Dividir por un separador | `"Ana,25,Quito".split(",")` | `['Ana', '25', 'Quito']` |

**Para recordar.** `split()` divide y `join()` une. Si tus datos son `"Ana, 25, Quito"`, al dividir por la coma quedan espacios al inicio de los dos últimos campos. Puedes limpiar cada campo con `strip()`.

---

[← Sección 3](03-Variables-y-tipos.md) · [Índice](00-Indice.md) · [Sección 5 →](05-Entrada-y-conversion.md)
