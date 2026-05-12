"""
Ejemplo: excepciones personalizadas
Herencia de Exception para modelar errores propios del dominio.
"""


class SaldoInsuficienteError(Exception):
    """Se lanza cuando no hay fondos para un débito."""

    def __init__(self, saldo: float, monto: float) -> None:
        self.saldo = saldo
        self.monto = monto
        super().__init__(f"Saldo {saldo} insuficiente para debitar {monto}.")


class Cuenta:
    def __init__(self, saldo: float) -> None:
        self.saldo = saldo

    def debitar(self, monto: float) -> None:
        if monto > self.saldo:
            raise SaldoInsuficienteError(self.saldo, monto)
        self.saldo -= monto


if __name__ == "__main__":
    c = Cuenta(100.0)
    try:
        c.debitar(30)
        print(f"Saldo tras débito: {c.saldo}")
        c.debitar(200)
    except SaldoInsuficienteError as e:
        print(f"Operación rechazada: {e}")
