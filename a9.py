print("=== 9. Precio final con descuento por porcentaje ===")

precio = int(input("ingrese el precio del producto: "))

porcentaje_descuento = int(input("ingrese el porcentaje del descuento: "))

descuento = precio * (porcentaje_descuento / 100)

precio_final = precio - descuento 

print("el precio final con descuento es:",int (precio_final))