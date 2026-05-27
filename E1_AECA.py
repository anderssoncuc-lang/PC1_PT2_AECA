#Andersson Enrrique Cuc Astun 
#Diccionario en Python

import pyfiglet

import pyfiglet
from colorama import Fore, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.GREEN + titulo + Style.RESET_ALL)

#En este ejercicio, se le pedirá al usuario que introduzca una divisa 
MONEDAS = {'Quetzal': 'Q', 'Dolar': '$', 'Euro': '€', 'Yen': '¥'}

#Valor de la moneda introducida por el usuario
moneda = input ("Introduce una divisa: ")

#Imprime el simbolo de la moneda
print(MONEDAS.get(moneda.title(), "La divisa no está registrada."))