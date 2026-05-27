#Andersson Enrrique Cuc Astun 
#Diccionario e\n Python

#Ponemos un titulo a color 
import pyfiglet

import pyfiglet
from colorama import Fore, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)


carrito_compra = {}
continuar = True
#Bucle While para llenar el diccionario con los productos y sus precios
while continuar:
    item = input ('Introduce un articulo:')
    precio = float(input('Introduce el precio de ' + item + ':'))
    carrito_compra[item] = precio
    continuar = input('¿Quieres añadir mas articulos? (si/no): ') == 'si'

#Imprime el diccionario con los productos y sus precios
coste = 0
for item, precio in carrito_compra.items():
    print(item, '\t', precio)
    coste += precio
print('Coste total: ', coste)

