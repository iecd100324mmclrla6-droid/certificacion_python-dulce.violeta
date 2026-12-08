def repartir(total, texto):
    try:
        return total / int(texto)
    except ValueError as error:
        print(f"Escribe un entero ({error})")
    except ZeroDivisionError:
        print("Debe haber al menos una persona")
    return None

print(repartir(20, "5"))
print(repartir(20, "0"))
print(repartir(20, "5.5"))