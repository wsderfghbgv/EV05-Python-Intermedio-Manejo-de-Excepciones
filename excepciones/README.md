# GA1-220501096-01-AA1-EV05 – Python intermedio: manejo de excepciones

Proyecto de evidencia: ejemplos de clase, reto práctico y documentación sobre excepciones en Python.

## Estructura del proyecto

```text
excepciones/
├── ejemplos/
│   ├── 01_try_except.py
│   ├── 02_finally_else.py
│   ├── 03_excepciones_especificas.py
│   ├── 04_raise.py
│   ├── 05_validacion_datos.py
│   └── 06_excepciones_personalizadas.py
├── reto/
│   └── dividir_numeros.py
└── README.md
```

## ¿Qué son las excepciones?

En Python, una **excepción** es un objeto que representa un error o una situación excepcional que interrumpe el flujo normal del programa (por ejemplo, dividir entre cero o convertir texto que no es número a entero). El lenguaje permite **capturar** esas situaciones con `try`/`except` para reaccionar sin que la aplicación termine de forma abrupta, y opcionalmente usar `else` y `finally` para completar el comportamiento.

## Diferencia entre `except`, `else` y `finally`

| Bloque | Cuándo se ejecuta |
|--------|-------------------|
| **`except`** | Solo si en el `try` ocurre una excepción que coincida con el tipo indicado (o con un `Exception` genérico si aplica). Ahí se corrige, se informa al usuario o se registra el error. |
| **`else`** | Solo si el `try` **terminó sin lanzar ninguna excepción**. Sirve para código que debe ejecutarse solo en el “camino feliz”, manteniendo el `try` enfocado en lo que puede fallar. |
| **`finally`** | **Siempre** se ejecuta al salir del conjunto `try`/`except`/`else`, haya o no excepción (salvo salidas extremas del proceso). Es útil para liberar recursos, cerrar archivos o mostrar un mensaje de cierre, como en el reto: *"Operación finalizada"*. |

## Reto: `dividir_numeros()`

La solución está en `reto/dividir_numeros.py`. La función:

1. Pide dos números con `input()`.
2. Los convierte a `int`.
3. Divide el primero entre el segundo.
4. Captura **`ValueError`** (entrada no numérica) y **`ZeroDivisionError`** (divisor cero) con mensajes personalizados.
5. En **`finally`** imprime siempre: `Operación finalizada`.

### Cómo ejecutar el reto

Desde la carpeta `excepciones` (o indicando la ruta al archivo):

```bash
python reto/dividir_numeros.py
```

### Capturas de ejecución del reto

Sustituye o complementa esta sección con **imágenes** (`capturas/`) tomadas en tu consola si tu instructor lo pide en formato captura de pantalla. A continuación se documenta el **mismo comportamiento** en texto (salida real de consola) como referencia.

**Caso 1 – División correcta (10 ÷ 2):**

```text
Ingrese el primer número (dividendo): 10
Ingrese el segundo número (divisor): 2
Resultado de la división: 5.0
Operación finalizada
```

**Caso 2 – `ValueError` (entrada no entera):**

```text
Ingrese el primer número (dividendo): abc
Ingrese el segundo número (divisor): 2
Error personalizado: los valores deben ser números enteros válidos.
Operación finalizada
```

**Caso 3 – `ZeroDivisionError` (divisor cero):**

```text
Ingrese el primer número (dividendo): 10
Ingrese el segundo número (divisor): 0
Error personalizado: no se puede dividir entre cero.
Operación finalizada
```

En todos los casos, el mensaje **"Operación finalizada"** aparece gracias al bloque **`finally`**, incluso cuando hubo error.

## Explicación del manejo de excepciones en el reto

- El **`try`** agrupa la lectura, conversión y división: ahí pueden aparecer `ValueError` (por `int()` con texto inválido) y `ZeroDivisionError` (por `a / 0`).
- Cada **`except`** muestra un mensaje claro y distinto para el usuario.
- El **`else`** imprime el resultado solo si no hubo excepción en el `try`.
- El **`finally`** garantiza el mensaje de cierre, lo que facilita depuración y da una señal uniforme de fin de la operación.

## Reflexión personal (completar con tu nombre y contexto)

El manejo adecuado de errores **evita cierres inesperados** del programa, **mejora la experiencia del usuario** con mensajes comprensibles y **facilita el mantenimiento** porque separa el flujo normal del manejo de fallos. Validar datos y anticipar excepciones (por ejemplo, división entre cero) hace el software más **robusto** y **profesional**. *(Amplía este párrafo con tu reflexión y ejemplos de tu práctica o del reto.)*

## Subida a GitHub

1. Crea un repositorio vacío en GitHub.
2. En la carpeta del proyecto:

   ```bash
  borr
   ```

3. Opcional: carpeta `excepciones/capturas/` con imágenes PNG/JPG de los tres casos del reto y enlázalas desde este README.

## Referencia

Material de apoyo indicado en la guía de aprendizaje (Notion) del curso.
