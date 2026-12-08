def convertir(texto):
    try:
        return int(texto)
    except ValueError:
        return "No se puede convertir"

print(convertir("ocho"))