---
name: token-efficiency
description: >-
  Limita lecturas y salidas al explorar un área grande o desconocida del
  repositorio. Usar al mapear el código, depurar un fallo que cruza varios
  archivos, o cuando el usuario pide ahorrar contexto. No usarla en un edit
  de un archivo ya localizado.
disable-model-invocation: true
---

# Eficiencia de contexto

Cargar solo lo necesario para decidir el siguiente paso.

## Orden

1. Localizar con grep el símbolo o el texto exacto. Acotar el directorio. Pedir pocos resultados.
2. Si no hay coincidencia literal, ampliar a una regex corta.
3. Leer solo el rango de líneas (unas 20–80) que contiene el símbolo.
4. Leer el archivo entero solo si tiene menos de 100 líneas, o si el grep ya mostró que todo el archivo importa.

No releer un rango ya presente en la conversación, salvo que el archivo haya cambiado o haga falta otro tramo.

## Salidas de terminal

Recortar listados, logs y volcados largos (`head` o `tail`, o filtrar errores). En el resumen dejar el hallazgo, no el volcado.

## Subagentes

Pasar la ruta, los rangos de línea y el objetivo. No pegar archivos enteros ni el historial de la conversación.
