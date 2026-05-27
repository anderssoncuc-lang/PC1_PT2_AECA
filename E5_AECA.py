#Andersson Enrrique Cuc Astun 
#Diccionario en Python

#Ponemos un titulo a color 
import pyfiglet

import pyfiglet
from colorama import Fore, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
print(Fore.BLACK + titulo + Style.RESET_ALL)

#Imprime el nombre de las asignaturas y sus creditos, luego imprime el total de creditos del curso
curso = {'Matematicas ': 6, 'Fisica': 4, 'Quimica': 5, 'Ingles': 3, 'Programacion': 7}
total_creditos = 0
#Bucle For para imprimir el nombre de las asignaturas y sus creditos
for asignatura, creditos in curso.items():
    print (asignatura, 'tiene', creditos, 'creditos')
    total_creditos += creditos
#Imprime el total de creditos del curso
print('El total de creditos del curso es:', total_creditos)