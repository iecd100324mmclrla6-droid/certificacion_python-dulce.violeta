def calcular_promedio_calificaciones(*calificaciones):

    return sum(calificaciones) / len(calificaciones)

cal1 = float(input("calificacione1: "))
cal2 = float(input("calificacione2: "))
cal3 = float(input("calificacione3: "))
cal4 = float(input("calificacione4: "))

print(calcular_promedio_calificaciones(cal1, cal2, cal3, cal4))