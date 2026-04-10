print("=== 24. Factura de servicios públicos ===")

consumo_agua = float(input("Ingrese el consumo de agua en m³: "))
valor_por_m3 = float(input("Ingrese el valor por m³: "))

valor_total = consumo_agua * valor_por_m3

print(f"Valor total de la factura: ${valor_total:,.2f}")
print()
