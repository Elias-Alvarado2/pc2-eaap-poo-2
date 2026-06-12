#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo=pyfiglet.figlet_format("EAAP")
console.print(f"[bold cyan] {titulo}[/bold cyan]")
class Persona:

# Se define el método constructor.
# Este método se ejecuta automáticamente al crear un objeto.
# self representa al objeto actual.
# nombre y edad son datos que recibirá el objeto.
    def __init__(self, nombre, edad):

# Se crea el atributo nombre dentro del objeto.
# Se almacena el valor recibido en el parámetro nombre.
        self.nombre = nombre

# Se crea el atributo edad dentro del objeto.
# Se almacena el valor recibido en el parámetro edad.
        self.edad = edad

# Se crea un objeto llamado persona1 utilizando la clase Persona.
# Se envían dos datos al constructor:
# nombre = "Carlos"
# edad = 30
persona1 = Persona("Elias", 17)

# Se imprime el valor almacenado en el atributo nombre
# del objeto persona1.
# El resultado que aparecerá en pantalla será: Carlos
print(persona1.nombre)
