print("===  Venta diaria de un almacén ===")

num_ventas = int(input("Ingrese el número de ventas realizadas: "))
total_vendido = 0
for i in range(1, num_ventas + 1):
    venta = float(input(f"Ingrese el valor de la venta {i}: "))
    
    total_vendido += venta


promedio = total_vendido / num_ventas if num_ventas > 0 else 0

print(f"Total vendido: ${total_vendido:,.2f}")
print(f"Promedio por venta: ${promedio:,.2f}")