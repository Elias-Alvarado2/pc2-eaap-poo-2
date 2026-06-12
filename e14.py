#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo=pyfiglet.figlet_format("EAAP")
console.print(f"[bold cyan] {titulo}[/bold cyan]")
# Se crea una clase llamada CuentaBancaria
class CuentaBancaria:

# Constructor de la clase
    def __init__(self, saldo):

# Atributo privado
# El usuario no debe modificarlo directamente
        self.__saldo = saldo

# Método público para depositar dinero
    def depositar(self, cantidad):
# Proceso interno oculto al usuario
        self.__saldo += cantidad

        print("Depósito realizado correctamente")

# Método publico para consultar saldo
    def consultar_saldo(self):

# Devuelve el saldo actual
        return self.__saldo

# Crear objeto
cuenta = CuentaBancaria(1000)

# Depositar dinero
cuenta.depositar(500)

# Consultar saldo
print("Saldo actual:", cuenta.consultar_saldo())
