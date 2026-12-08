def convertir_cm_a_m(texto):
    try:
        cm = float(texto)
    except ValueError:
        print("Dato inválido: escribe un número")
    else:
        metros = cm / 100
        print(f"{cm} cm = {metros} m")

convertir_cm_a_m("250")
convertir_cm_a_m("dos")