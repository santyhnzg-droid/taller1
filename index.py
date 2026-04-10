from colorama import init, Fore, Style
import os
import sys
import subprocess

init()

ALGORITMOS = {
    1:  "Promedio de tres números",
    2:  "Total de una compra",
    3:  "Conversión de Celsius a Fahrenheit",
    4:  "Salario semanal",
    5:  "Salario con horas extras",
    6:  "Factura de compra",
    7:  "Descuento por compra",
    8:  "Venta con descuento por porcentaje",
    9:  "Precio final con descuento por porcentaje",
    10: "Total de compra con varios productos",
    11: "Comisión por ventas",
    12: "Comisión por ventas escalonada",
    13: "Promedio de notas",
    14: "Nota definitiva",
    15: "Número mayor",
    16: "Número par o impar",
    17: "Edad de una persona",
    18: "Clasificación por edad",
    19: "Conversión de moneda",
    20: "Cálculo de intereses simples",
    21: "Cálculo de intereses compuestos",
    22: "Control de inventario",
    23: "Costo de envío",
    24: "Factura de servicios públicos",
    25: "Venta diaria de un almacén",
    26: "Área y perímetro de un círculo",
}

while True:
    print(Fore.MAGENTA + "==========================================")
    print("  Taller 1 - Algoritmos básicos en Python")
    print("  By Santiago Hernandez Galeano")
    print("==========================================" + Style.RESET_ALL)
    print()

    for num, titulo in ALGORITMOS.items():
        print(f"  {Fore.CYAN}{num:>2}.{Style.RESET_ALL} {titulo}")

    print()
    print(f"  {Fore.RED}  0. Salir{Style.RESET_ALL}")
    print()

    opcion = input("  Seleccione una opción: ").strip()

    print()

    if opcion == "0":
        print(Fore.YELLOW + "  Saliendo del programa..." + Style.RESET_ALL)
        print()
        break

    if opcion.isdigit() and 1 <= int(opcion) <= 26:
        num = int(opcion)
        archivo = f"a{num}.py"
        titulo = ALGORITMOS[num]

        if os.path.exists(archivo):
            print(Fore.GREEN + f"  ── Algoritmo {num}: {titulo} ──" + Style.RESET_ALL)
            print()
            subprocess.run([sys.executable, archivo])
        else:
            print(Fore.RED + f"  Error: no se encontró el archivo '{archivo}'." + Style.RESET_ALL)
    else:
        print(Fore.RED + "  Opción inválida. Ingrese un número entre 0 y 26." + Style.RESET_ALL)

    print()
    input("  Presiona Enter para continuar...")
    print()