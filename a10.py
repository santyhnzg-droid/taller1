print("=== 10. Total de compra con varios productos ===")

cantidad_productos = int(input("ingrese la cantidad del producto: "))

total = 0

for i in range(cantidad_productos):
    precio = int(input("ingrese el precio del producto: "))
    total = total + precio 

    print("eltotal de la compra es: ", total )
    