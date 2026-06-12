#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo=pyfiglet.figlet_format("EAAP")
console.print(f"[bold cyan] {titulo}[/bold cyan]")
# SE CREA LA CLASE PERSONA

class Persona:
# Se define un método llamado saludar.
# self representa al objeto que ejecuta el método.
# nombre es un parámetro que recibira información cuando el método sea llamado.
    def saludar(self, nombre):

# Se muestra un mensaje en pantalla.
# La f antes de las comillas indica una f-string.
# Permite insertar el valor de la variable nombre dentro del texto.
        print(f"Hola, {nombre}")

# Se crea un objeto llamado p a partir de la clase Persona.
p = Persona()

# El objeto p ejecuta el método saludar().
# Se envía el valor "Ana" como argumento al parámetro nombre.
p.saludar("Elias")