#EJ3 SNPT
#sofia patzan 
# Ejercicio de listas 3
import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("Sofia")

print(Fore.CYAN + titulo + Style.RESET_ALL)

# Mostrar texto rojo
print(Fore.RED + "Texto en color rojo" + Style.RESET_ALL)

print("sofia patzan😜")

notas = [] #Hacemos donde se guardara la lista 
for indice in range(1, 6):
    while True: #Hacemos un while
        #Pedimos que introduzcan las notas
        nota = int(input("Introduce la nota %d: " % indice))
        if nota >= 0 and nota <= 100: break
    notas.append(nota)

# Muestro resultados
print("Notas: ", end="")
for nota in notas:
    print(nota, " ", end="")
print()
print("Nota media: ", sum(notas) / len(notas))
print("Nota max: ", max(notas))
print("Nota min: ", min(notas))

