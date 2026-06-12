#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo=pyfiglet.figlet_format("EAAP")
console.print(f"[bold cyan] {titulo}[/bold cyan]")
class Perro:

# Se define un método llamado ladra.
# Un método es una función que pertenece a una clase.
# self representa al objeto que ejecutará el método.
    def ladra(self):

# Muestra en pantalla el sonido que hace el perro.
        print("Guau")

# Se crea un objeto llamado mi_perro
# a partir de la clase Perro.
mi_perro = Perro()

# El objeto mi_perro ejecuta el método ladra().
# Al ejecutarse, se mostrará el mensaje "Guau".
mi_perro.ladra()

