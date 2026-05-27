#Andersson Enrrique Cuc Astun 
#Diccionario en Python

#Ponemos un titulo a color 
import pyfiglet

import pyfiglet
from colorama import Fore, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.GREEN + titulo + Style.RESET_ALL)

#Imprimimos el nombre del mes a partir de un numero introducido por el usuario
meses = {1: 'Enero', 2: 'Febrero', 3: 'Marzo', 4: 'Abril', 5: 'Mayo', 6: 'Junio', 7: 'Julio', 8: 'Agosto', 9: 'Septiembre', 10: 'Octubre', 11: 'Noviembre', 12: 'Diciembre'}
fecha = input("Introduce una fecha en formato dd/mm/aaaa: ")
fecha = fecha.split('/')

#Imprime la fecha con el nombre del mes
print(fecha[0], 'de', meses[int(fecha[1])], 'de', fecha[2])



