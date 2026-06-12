#EAAP
import pyfiglet
from rich.console import Console
console = Console()
titulo=pyfiglet.figlet_format("EAAP")
console.print(f"[bold cyan] {titulo}[/bold cyan]")
# Se crea una clase llamada Perro.
class Perro:

# Método sonido.
# Devuelve el sonido característico del perro.
    def sonido(self):

# Retorna la palabra Guau.
        return "Guau"

# Se crea una clase llamada Gato.
class Gato:

# Método sonido.
# Tiene el mismo nombre que el método de la clase Perro.
    def sonido(self):

# Retorna la palabra Miau.
        return "Miau"

# Se crea una lista llamada animales.
# Dentro de la lista se almacenan objetos de diferentes clases.
animales = [Perro(), Gato() ]

# Se recorre cada objeto almacenado en la lista.
for animal in animales:

# Se ejecuta el método sonido() de cada objeto.
# Dependiendo del objeto, el resultado será diferente.
    print(animal.sonido())