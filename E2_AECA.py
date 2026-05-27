#Andersson Enrrique Cuc Astun 
#Diccionario en Python

#Ponemos un titulo a color 
import pyfiglet

import pyfiglet
from colorama import Fore, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.RED + titulo + Style.RESET_ALL)

#Llenar los datos de una persona y guardarlos en un diccionario, luego imprimirlos
nombre = input("¿Como se llama?: ")
edad = input("¿Cuantos años tienes?: ")
clave = input("¿Cual es tu clave?: ")
direccion = input("¿Cual es tu direccion?: ")
telefono = input("¿Cual es tu numero de telefono?: ")
persona = {'nombre': nombre, 'edad': edad, 'clave': clave, 'direccion': direccion, 'telefono': telefono}
print(persona['nombre'], 'tiene', persona['edad'], 'años, vive en',persona ['direccion'], 'su clave es', persona['clave'], 'y su numero de telefono es', persona['telefono'])