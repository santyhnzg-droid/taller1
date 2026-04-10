import math

print("=== 21. Cálculo de intereses compuestos ===")
print()

capital_inicial = float(input("Ingrese el capital inicial: "))
tasa_interes = float(input("Ingrese la tasa de interés (% por período): "))
num_periodos = int(input("Ingrese el número de períodos: "))

monto_final = capital_inicial * math.pow(1 + (tasa_interes / 100), num_periodos)
interes_ganado = monto_final - capital_inicial

print()
print(f"Monto final: ${monto_final:,.2f}")
print(f"Interés ganado: ${interes_ganado:,.2f}")
print()