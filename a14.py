print("=== 14. Nota definitiva ===")

talleres = float(input("Ingrese la nota de talleres (30%): "))
examen_parcial = float(input("Ingrese la nota del examen parcial (30%): "))
examen_final = float(input("Ingrese la nota del examen final (40%): "))

nota_final = (talleres * 0.30) + (examen_parcial * 0.30) + (examen_final * 0.40)


print("La nota definitiva es: ", nota_final)