#EJ1 SNPT
#sofia patzan 
# Ejercicio de listas 1
import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Sofia")

print(Fore.CYAN + titulo + Style.RESET_ALL)

# Mostrar texto rojo
print(Fore.RED + "Texto en color rojo" + Style.RESET_ALL)

print("sofia patzan😜")

#Hacemos una import para que funcione correctamente 
import random

lista_numeros = [] #Hacemos la lista
# Primer recorrido para leer la lista
for indice in range(1, 11):
    lista_numeros.append(random.randint(1, 10))

# Segundo recorrido para mostrar el resultado
for numero in lista_numeros:
    #Hacemos el print para mostrar el resultado 
    print(numero, " 😎", numero ** 2, "🫡 ", numero ** 3)
