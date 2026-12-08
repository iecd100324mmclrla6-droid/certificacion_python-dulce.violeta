#Dulce Violeta Ildefonso Cruz
def aplicar_operacione(numeros,operacion):
    resultados=[]
    for numero in numeros:
        resultados.append(operacion(numero))
    return resultados 
def cuadrado(numero):
    return numero **2
print(aplicar_operacione([2,3,4], cuadrado))