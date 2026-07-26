# Invertir una lista manualmente

def invertir_manual(lista):
    """Invierte el orden de los elementos sin usar reverse() o [::-1]."""
    invertida = []
    for i in range(len(lista) - 1, -1, -1):
        invertida.append(lista[i])
    return invertida


def main():
    print("=== Invertir Lista ===\n")

    numeros = []

    try:
        for i in range(6):
            valor = int(input(f"Número {i+1}: "))
            numeros.append(valor)

        if len(numeros) == 0:
            print("No se ingresaron números.")
            return

        invertida = invertir_manual(numeros)

        print(f"\nOriginal: {numeros}")
        print(f"Invertida (manual): {invertida}")
        print(f"Invertida con [::-1]: {numeros[::-1]}")

        if invertida == numeros[::-1]:
            print("Los resultados coinciden.")

    except ValueError:
        print("Error: Ingresa solo números enteros.")


if __name__ == "__main__":
    main()
