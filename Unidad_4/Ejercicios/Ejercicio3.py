texto = input("¿Cuantos boletos necesitas?")
try:
    cantidad=int(texto)
    print(f"Boletos necesitados{cantidad}")
except ValueError:
    print("Escribe un numero entero")
print("Fin del registro")