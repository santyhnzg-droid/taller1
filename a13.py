print("=== 13. Promedio de notas ===")

notas = float(input("Ingrese la primera nota: "))
notas2 = float(input("Ingrese la segunda nota: "))   
notas3 = float(input("Ingrese la tercera nota: "))

promedio = (notas + notas2 + notas3) / 3
if promedio >= 3.0:
    print("El estudiante aprueba con un promedio de: ", promedio)

else:
    print("El estudiante no aprueba con un promedio de: ", promedio)