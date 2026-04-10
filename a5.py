
print("=== 5. Salario con Horas extras ===")

hora = int(input("ingrese cantidad de horas trabajadas semanales: "))
valor = int(input("ingrese el valor por hora: "))

if hora > 40:
    extra = hora - 40
    salario = (40 * valor) + (extra * valor * 1.5)

    
print("El salario semanal total es: ", int(salario))  
