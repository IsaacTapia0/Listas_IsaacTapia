# Encontrar máximo y mínimo de una lista manualmente

def maximo_manual(lista):
    """Encuentra el valor máximo de la lista sin usar max()."""
    if len(lista) == 0:
        return None
    maximo = lista[0]
    for num in lista[1:]:
        if num > maximo:
            maximo = num
    return maximo


def minimo_manual(lista):
    """Encuentra el valor mínimo de la lista sin usar min()."""
    if len(lista) == 0:
        return None
    minimo = lista[0]
    for num in lista[1:]:
        if num < minimo:
            minimo = num
    return minimo


def main():
    print("=== Máximo y Mínimo Manual ===\n")

    numeros = []

    try:
        for i in range(8):
            valor = int(input(f"Número {i+1}: "))
            numeros.append(valor)

        if len(numeros) == 0:
            print("No se ingresaron números.")
            return

        mayor_manual = maximo_manual(numeros)
        menor_manual = minimo_manual(numeros)

        print(f"\nLista ingresada: {numeros}")
        print(f"Mayor (manual): {mayor_manual}")
        print(f"Menor (manual): {menor_manual}")
        print(f"Mayor con max(): {max(numeros)}")
        print(f"Menor con min(): {min(numeros)}")

    except ValueError:
        print("Error: Ingresa solo números enteros.")


if __name__ == "__main__":
    main()
