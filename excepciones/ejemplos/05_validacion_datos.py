"""
Ejemplo: validación de datos con excepciones
Combina validación previa y manejo de errores al convertir o procesar entradas.
"""


def edad_valida(texto: str) -> int:
    edad = int(texto)
    if edad < 0 or edad > 120:
        raise ValueError("La edad debe estar entre 0 y 120.")
    return edad


if __name__ == "__main__":
    muestras = ["25", "abc", "200"]
    for s in muestras:
        try:
            print(f"'{s}' -> {edad_valida(s)}")
        except ValueError as e:
            print(f"'{s}' -> inválido: {e}")
