#Andersson Enrrique Cuc Astun 
#Diccionario en Python

#Ponemos un titulo a color 
import pyfiglet

import pyfiglet
from colorama import Fore, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.YELLOW + titulo + Style.RESET_ALL)

frutas = {'Platano': 1.35, 'Manzana': 0.8, 'Pera': 0.85, 'Naranja': 0.7}
fruta = input("¿Que fruta quieres comprar?: ").title()
kg = float(input("¿Cuantos kg quieres comprar?: "))
if fruta in frutas:
    print (kg, 'kg de', fruta, 'Valen Q.', frutas[fruta] * kg)
else:
    print("Lo siento, la fruta", fruta, " no está disponible.")
    