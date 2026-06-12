#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo=pyfiglet.figlet_format("EAAP")
console.print(f"[bold cyan] {titulo}[/bold cyan]")
#hacer la clase perro
class Perro:
    #definimos el self e imprimimos guau
    def ladrar(self):
        print("Guau")