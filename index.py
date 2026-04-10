
from colorama import init, Fore, Back, Style
import os    # Interactua con el sistema operativo (archivos, directorios, rutas,variables de entorno, etc.)
import sys   # maneja la configuracion y el entno de interpretacion de python(argumentos de linea de comandos, rutas de modulos)
import subprocess

init()  # Initialize colorama

while True:
    print(Fore.MAGENTA+"==========================================")
    print("Taller 1 - algoritmos basicos en python")
    print("By Santiago Hernandez Galeano")
    print("==========================================\n")

    for i in range(1, 26):
        print(f"Ejecutar algoritmo {i}")
    print("0. Salir\n")

    opcion = input("seleccione una opcion: ")

    if opcion == "0":
        print("Saliendo del programa...")
        break

    if opcion.isdigit() and 1 <= int(opcion) <= 25:
        archivo = f"a{opcion}.py"

        if os.path.exists(archivo):
            subprocess.run([sys.executable, archivo])
        else:
            print(f"no existe {archivo}")
    else:
        print("Opcion invalida.")
        


    input("Presiona Enter para continuar...")



        