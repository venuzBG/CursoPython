# 07 · Condicionales y diagramas de flujo

[Volver al índice](00-Indice.md)

## Una condición con if

`if` comprueba una condición. Si se cumple, Python ejecuta las líneas que están sangradas debajo. Al terminar ese bloque, continúa con la siguiente línea que esté al mismo nivel que el `if`. Usa dos puntos al final de la condición y cuatro espacios de sangría para el bloque.

```python
edad = 16
if edad >= 18:
    print("Cumple el requisito de edad")
print("Revisión terminada")
```

Con `16` se imprime solo el último mensaje. Con `18` se imprimen los dos. El siguiente diagrama representa exactamente ese recorrido.

```mermaid
flowchart TD
    A([Inicio]) --> B{"¿Edad mayor o igual a 18?"}
    B -->|Sí| C["Mostrar que cumple el requisito"]
    B -->|No| D["Mostrar revisión terminada"]
    C --> D
    D --> E([Fin])
```

## Dos caminos con else

`else` indica qué hacer cuando la condición del `if` es falsa. En este ejemplo, cada edad lleva a un solo mensaje.

```python
edad = 16
if edad >= 18:
    print("Cumple el requisito de edad")
else:
    print("Aún no cumple el requisito")
```

```mermaid
flowchart TD
    A([Inicio]) --> B{"¿Edad mayor o igual a 18?"}
    B -->|Sí| C["Mostrar que cumple el requisito"]
    B -->|No| D["Mostrar que aún no lo cumple"]
    C --> E([Fin])
    D --> E
```

Para leer ambos diagramas, sigue las flechas desde el óvalo de inicio. Cada rombo plantea una pregunta y cada rectángulo indica una acción.

## Varias condiciones con elif

Python evalúa las condiciones de arriba hacia abajo y ejecuta la **primera rama verdadera**. El `else` final cubre lo que queda. Puedes comprobar este orden con tres franjas de edad de un ejercicio.

```python
edad = 15
if edad >= 18:
    print("Grupo de 18 años en adelante")
elif edad >= 13:
    print("Grupo de 13 a 17 años")
else:
    print("Grupo menor de 13 años")
```

Cuando Python llega al `elif`, ya sabe que `edad` es menor que 18. Con `15` entra en la segunda rama. Si probaras `edad >= 13` primero, también capturaría los casos de 18 en adelante.

## Expresión condicional

Si solo necesitas elegir entre dos valores, puedes escribir `valor_si_cumple if condicion else valor_alternativo`. También se conoce como **operador ternario**.

```python
edad = 18
acceso = "Permitido" if edad >= 18 else "Pendiente"
print(acceso)  # Permitido
```

---

[← Sección 6](06-Operadores.md) · [Índice](00-Indice.md) · [Sección 8 →](08-Ciclos.md)
