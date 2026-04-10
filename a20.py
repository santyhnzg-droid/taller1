print("=== 20. Cálculo de intereses simples ===")


capital = float(input("Ingrese el capital inicial: "))
tasa_interes = float(input("Ingrese la tasa de interés (% anual): "))
tiempo_meses = int(input("Ingrese el tiempo en meses: "))

tiempo_anios = tiempo_meses / 12
interes_simple = capital * (tasa_interes / 100) * tiempo_anios
valor_total = capital + interes_simple

print(f"Interés simple: ${interes_simple:,.2f}")
print(f"Valor total a pagar: ${valor_total:,.2f}")
print()