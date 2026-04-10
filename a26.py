import math

print("=== 26. Área y perímetro de un círculo ===")
print()

radio = float(input("Ingrese el radio del círculo: "))

area = math.pi * math.pow(radio, 2)
perimetro = 2 * math.pi * radio

print()
print("Área: ", round(area, 2))
print("Perímetro: ", round(perimetro, 2))
print()