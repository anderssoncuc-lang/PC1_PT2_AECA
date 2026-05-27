#Andersson Enrrique Cuc Astun 
#Diccionario en Python

#Ponemos un titulo a color 
import pyfiglet

import pyfiglet
from colorama import Fore, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.CYAN + titulo + Style.RESET_ALL)

#Crear un diccionario vacio y llenarlo con los datos de una persona, luego imprimirlos
persona = {}
continuar = True
#Bucle While para llenar el diccionario con los datos de la persona
while continuar:
    clave = input("¿Que dato quieres introducir?")
    valor = input(clave + ':')
    persona[clave] = valor
    print(persona)
#Imperme el diccionario con los datos de la persona
    continuar = input('¿Quieres añadir mas inofrmacion? (si/no): ') == 'si'