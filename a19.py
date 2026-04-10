print("=== 19. Conversión de moneda ===")

print(" Conversión de moneda ")

pesos = float(input("Ingrese el valor en pesos colombianos: "))

tasa_cambio = float(input("Ingrese la tasa de cambio (pesos por dólar): "))

dolares = pesos / tasa_cambio


print(f"${pesos:,.2f} COP = ${dolares:,.2f} USD")
print()