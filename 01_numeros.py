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


# Solicitar 10 números al usuario
numeros = []
for i in range(10):
    num = int(input("Número {}: ".format(i+1)))
    numeros.append(num)

# Contar y mostrar resultados
p, i = contar_pares_impares(numeros)
print("Pares:", p)
print("Impares:", i)
