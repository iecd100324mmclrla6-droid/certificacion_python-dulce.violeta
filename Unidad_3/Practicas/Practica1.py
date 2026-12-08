#Dulce
def crear_archivo():
    try: 
        nombre_archivo=input("Ingresa tu nombre:")
        grupo_archivo=input("Ingresa tu grupo:")
        promedio_archivo=input("Ingresa tu promedio:")

        with open("datos.txt","x", encoding="utf-8") as archivo:
          archivo.write(f"nombre: {nombre_archivo}\n")
          archivo.write(f"grupo: {grupo_archivo}\n")
          archivo.write(f"promedio: {promedio_archivo}\n")
          print("Archivo creado")
    except FileExistsError:
        print("El archivo ya existe no se puede crear de nuevo")
def leer_archivo():
    with open("datos.txt", "r", encoding="utf-8") as archivo:
        primera = archivo.readline()
        print("Primera linea:", repr(primera))
        resto = archivo.read()
        print("Texto restante:", repr(resto))
        print("Lectura al final:", repr(archivo.readline()))
        archivo.seek(0)
        for linea in archivo:
         print(linea.rstrip("\n"))
print("1.crear archivo")
print("1.leer archivo")
opcion=int(input("Introduce tu opcion (1/2)"))
if opcion==1:
    crear_archivo()
elif opcion==2:
    leer_archivo()
else:
    print("Opcion no valida")