"""
Reto – Manejo de excepciones
Función dividir_numeros(): solicita dos enteros, divide el primero entre el segundo
y maneja ValueError y ZeroDivisionError con mensajes personalizados.
El bloque finally muestra siempre: "Operación finalizada".
"""


def dividir_numeros() -> None:
    try:
        a_texto = input("Ingrese el primer número (dividendo): ")
        b_texto = input("Ingrese el segundo número (divisor): ")
        a = int(a_texto)
        b = int(b_texto)
        cociente = a / b
    except ValueError:
        print("Error personalizado: los valores deben ser números enteros válidos.")
    except ZeroDivisionError:
        print("Error personalizado: no se puede dividir entre cero.")
    else:
        print(f"Resultado de la división: {cociente}")
    finally:
        print("Operación finalizada")


if __name__ == "__main__":
    dividir_numeros()
