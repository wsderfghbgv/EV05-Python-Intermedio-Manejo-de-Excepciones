"""
Ejemplo: try y except
Captura errores en tiempo de ejecución sin detener todo el programa.
"""


def leer_entero(mensaje: str) -> int:
    try:
        return int(input(mensaje))
    except ValueError:
        print("Error: debes ingresar un número entero válido.")
        return 0


if __name__ == "__main__":
    n = leer_entero("Ingresa un entero: ")
    print(f"Valor procesado: {n}")
