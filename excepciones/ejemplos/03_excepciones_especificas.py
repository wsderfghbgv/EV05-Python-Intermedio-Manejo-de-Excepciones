"""
Ejemplo: excepciones específicas
Se captura cada tipo de error con su propio except para mensajes y acciones claras.
"""


def acceder_lista(indices: list[int]) -> None:
    datos = [10, 20, 30]
    for i in indices:
        try:
            print(datos[i])
        except IndexError:
            print(f"Índice fuera de rango: {i}")
        except TypeError:
            print("El índice debe ser un entero.")


if __name__ == "__main__":
    acceder_lista([0, 2, 5])
