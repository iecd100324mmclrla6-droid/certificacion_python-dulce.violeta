def calcular(precio1,precio2,precio3):
    calcular=(precio1+precio2+precio3)
    return calcular
def calcular_Iva(calcular):
    calcular_Iva=(calcular * 0.16)
    return calcular_Iva
def ventaTotal(calcular , calcular_Iva):
    ventaTotal=(calcular + calcular_Iva)
    return ventaTotal
subtotal=calcular(100,200,300)
iva=calcular_Iva(subtotal)
total=ventaTotal(subtotal,iva)
print("venta sin iva:",subtotal)
print("iva", iva)
print("venta mas el iva:",total) 