#EJ2 SNPT
#sofia patzan 
# Ejercicio de listas 2
import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Sofia")

print(Fore.CYAN + titulo + Style.RESET_ALL)

# Mostrar texto rojo
print(Fore.RED + "Texto en color rojo" + Style.RESET_ALL)

print("sofia patzan😜")
#Creamos las listas
lista1 = []
lista2 = []

# Recorro la lista1 y leo cada elemento 
for indice in range(1, 6):
    lista1.append(input("Dame la cadena 😾%d: " % indice))

# Copio la lista1 en la lista2 en orden inverso
lista2 = lista1[::-1]

# Recorro el vector2 para mostrarlo
for cadena in lista2:

    #Hacemos el print de la cadena 
    print(cadena)


