#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo=pyfiglet.figlet_format("EAAP")
console.print(f"[bold cyan] {titulo}[/bold cyan]")
#hacemos la clase carro, declaramos las ruedas e imprimimos
class Carro:
    ruedas=4
print(Carro.ruedas)