#Dulce Violeta
n1 = float(input("Ingresa el primer numero:"))
n2 = float(input("Ingresa el segundo numero:"))
n3 = float(input("Ingresa el tercer numero:"))
promedio = (n1 + n2 + n3) / 3
if promedio > 10:
    raise ValueError("El promedio no deve de ser mayor a 10")
print(promedio)