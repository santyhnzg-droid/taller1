print("Ejercicio 2 - Calcular el total de una compra")

try:
    cantidad_productos = int(input("ingrese la cantidad de productos: "))
    if cantidad_productos <= 0:
        print("La cantidad debe ser mayor a 0")
    else:
        total = 0
        for i in range(cantidad_productos):
            precio = float(input(f"ingrese el precio del producto {i+1}: "))
            total = total + precio
        print(f"el total de la compra es: ${total:.2f}")
except ValueError:
    print("Error: ingrese un número válido")
