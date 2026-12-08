def minutos_a_horas():
 try:
    dato = input("Ingresa los minutos:")
    minutos=float(dato)
    if minutos < 0:
        print("Error no puedes poner minutos negativos")
    else:
        horas = minutos / 60
        print(f"{minutos} minutos son{horas} horas")
 except ValueError:
        print("Error debes de escribir solo numeros")
 except TypeError:
        print("El dato no es valido")
 finally:
        print("Programa finalizado")
#Llamamos la funcion directamente una vez
minutos_a_horas()