"""Intentar eliminar y avisa si el archivo no existe"""
import os 
try:
    #Busca el archivo en la carpeta de trabajo 
    # he intentar eliminarlo
    os.remove("borrador.txt")
except FileExistsError:
    print("El archivo ya no existe")