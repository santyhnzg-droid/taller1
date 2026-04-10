print("=== 18. Clasificación por edad ===")

print(" Clasificación por edad")

edad = int(input("Ingrese la edad de la persona: "))

if edad < 18:
    print("Menor de edad")
elif edad < 60:
    print("Adulto")
else:
    print("Adulto mayor")
print()