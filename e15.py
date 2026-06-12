
#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo=pyfiglet.figlet_format("EAAP")
console.print(f"[bold cyan] {titulo}[/bold cyan]")
# Clase Alumno
class Alumno:

# Constructor
    def __init__(self, nombre, nota1, nota2) :

        self.nombre = nombre
        self.nota1 = nota1
        self.nota2 = nota2

# Método para calcular promedio
    def mostrar_promedio(self):

        promedio = (self.nota1 + self.nota2) / 2

        return promedio

# Crear objeto
alumno1 = Alumno("Carlos", 80, 90)

# Mostrar promedio
print("Promedio:", alumno1.mostrar_promedio())