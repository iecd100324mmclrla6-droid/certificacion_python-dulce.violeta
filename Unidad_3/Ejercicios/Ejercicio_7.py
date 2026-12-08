"""Demuestra como crear, verificar yeliminar un archivo de prueba"""
import os
from tempfile import TemporaryDirectory
#Crea una carpeta temporal que se limpia al salir del bloque with
with TemporaryDirectory() as carpeta:
    #Construye la ruta de borrador.txt dentro de la carpeta temporal
    ruta = os.path.join(carpeta, "borrador.txt")
    #El modo "x" crea un archivo nuevo y evita sobreescribir uno exixtente
    with open(ruta,"x", encoding="utf-8") as archivo:
       archivo.write("Prueba de eliminacion")    
    #esxits()comprueba si la ruta existe e isfile() 
    # si el archivo exite
    print("Existe:", os.path.exists(ruta))
    print("Es archivo", os.path.isfile(ruta))
    #El bloque with open() ya cerro el archivo ahora se puede eliminar
    os.remove(ruta)
    print("Aun existe:", os.path.exists(ruta))