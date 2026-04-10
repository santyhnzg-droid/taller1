print("=== 5. Salario con horas extras ===")
print()

hora = int(input("Ingrese la cantidad de horas trabajadas semanales: "))
valor = int(input("Ingrese el valor por hora: "))

if hora > 40:
    extra = hora - 40
    salario = (40 * valor) + (extra * valor * 1.5)
else:
    salario = hora * valor

print()
print("El salario semanal total es: $", int(salario))
print()