print("=== 12. Comisión por ventas con comision escalonada ===")

ventasm = int(input("ingrese el valor de ventas mensuales: "))

if ventasm > 1000000:
    comision = ventasm * 0.10
else: 
    comision = ventasm * 0.05

print("la comision es: ", int(comision))