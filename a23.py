print("=== 23. Costo de envío ===")

peso = float(input("Ingrese el peso del paquete en kg: "))
if peso <= 5:
    costo_envio = 10000
else:
    costo_envio = 20000
    
print(f"El costo de envío es: ${costo_envio:,}")
print()