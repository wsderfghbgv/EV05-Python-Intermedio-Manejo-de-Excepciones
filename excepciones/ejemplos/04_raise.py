"""
Ejemplo: raise
Lanza una excepción de forma explícita cuando una regla de negocio no se cumple.
"""


def raiz_cuadrada(x: float) -> float:
    if x < 0:
        raise ValueError("No existe raíz real de un número negativo.")
    return x**0.5


if __name__ == "__main__":
    try:
        print(raiz_cuadrada(9))
        print(raiz_cuadrada(-1))
    except ValueError as e:
        print(f"Capturado: {e}")
