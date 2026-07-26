# Sumar elementos de una lista

def sumar_lista(lista):
    """Suma todos los elementos de la lista usando un bucle."""
    suma = 0
    for num in lista:
        suma += num
    return suma


def main():
    print("=== Suma de Elementos ===\n")

    numeros = []

    try:
        for i in range(5):
            valor = int(input(f"Ingrese número {i+1}: "))
            numeros.append(valor)

        if len(numeros) == 0:
            print("No se ingresaron números.")
            return

        total = sumar_lista(numeros)
        total_sum = sum(numeros)

        print(f"\nLista ingresada: {numeros}")
        print(f"Suma con bucle: {total}")
        print(f"Suma con sum(): {total_sum}")

        if total == total_sum:
            print("Los resultados coinciden.")

    except ValueError:
        print("Error: Ingresa solo números enteros.")


if __name__ == "__main__":
    main()
