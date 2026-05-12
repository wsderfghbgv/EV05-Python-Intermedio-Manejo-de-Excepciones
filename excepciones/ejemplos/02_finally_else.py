"""
Ejemplo: else y finally con try/except
- else: se ejecuta si NO hubo excepción en try.
- finally: siempre se ejecuta (útil para limpieza o mensajes finales).
"""

from typing import Optional


def dividir_seguro(a: float, b: float) -> Optional[float]:
    try:
        resultado = a / b
    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero.")
        return None
    else:
        print("División realizada sin errores.")
        return resultado
    finally:
        print("Bloque finally: fin del intento de división.")


if __name__ == "__main__":
    print(dividir_seguro(10, 2))
    print(dividir_seguro(10, 0))
