#EJ4 SNPT
#sofia patzan 
# Ejercicio de listas 4
import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Sofia")

print(Fore.CYAN + titulo + Style.RESET_ALL)

# Mostrar texto rojo
print(Fore.RED + "Texto en color rojo" + Style.RESET_ALL)

print("sofia patzan😜")
#hacemos la lista
lista = []
#Pedimos que ingrese el numero de la lista 
numero = int(input("Introduce el numero que desees de la lista"))
while numero >= 0: #Usamos while para la lista
    lista.append(numero)
    numero = int(input("Introduce un numero de la lista "))#Pedimos que intoduzcan un numero de la lista

for numero in lista:#Hacemos el resultado de la lista 
    print(numero, " ", end="")
