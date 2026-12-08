import sys
import math

if len (sys.argv) != 2:
    sys.exit("Uos: python raiz.py NUMERO")

numero= float(sys.argv[1])
resultado=math.sqrt(numero)

print(f"La raiz cuadrada de {numero} es {resultado}")