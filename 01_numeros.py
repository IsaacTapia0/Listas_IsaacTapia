# Contar números pares e impares en una lista

def contar_pares_impares(numeros):
    """Cuenta cuántos números pares e impares hay en la lista."""
    pares = 0
    impares = 0

    for num in numeros:
        if num % 2 == 0:
            pares += 1
        else:
            impares += 1

    return pares, impares


def main():
    print("=== Contador de Pares e Impares ===\n")

    numeros = []

    try:
        for i in range(10):
            num = int(input(f"Número {i+1}: "))
            numeros.append(num)

        p, imp = contar_pares_impares(numeros)

        print(f"\nLista ingresada: {numeros}")
        print(f"Pares: {p}")
        print(f"Impares: {imp}")

    except ValueError:
        print("Error: Ingresa solo números enteros.")


if __name__ == "__main__":
    main()
