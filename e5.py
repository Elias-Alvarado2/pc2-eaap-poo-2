#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo=pyfiglet.figlet_format("EAAP")
console.print(f"[bold cyan] {titulo}[/bold cyan]")
# NombreClase debe reemplazarse por el nombre que deseamos dar a la clas
class NombreClase:

# Se define el método constructor.
# _init_ se ejecuta automáticamente al crear un objeto.
# self representa al objeto actual.
# atributo1 y atributo2 son parámetros que recibirá el constructor.
    def __init__(self, atributo1, atributo2):

# Se crea el atributo atributo1 dentro del objeto.
# Se almacena el valor recibido en el parámetro atributo1.
        self.atributo1 = atributo1

# Se crea el atributo atributo2 dentro del objeto.
# Se almacena el valor recibido en el parámetro atributo2.
        self.atributo2 = atributo2