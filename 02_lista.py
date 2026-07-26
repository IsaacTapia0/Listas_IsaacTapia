# Sumar elementos de una lista

def sumar_lista(lista):
    """Suma todos los elementos de la lista usando un bucle."""
    suma = 0
    for num in lista:
        suma += num
    return suma


# Solicitar 5 números al usuario
numeros = []

for i in range(5):
    valor = int(input(f"Ingrese número {i+1}: "))
    numeros.append(valor)

# Comparar suma manual vs función sum()
total = sumar_lista(numeros)
total_sum = sum(numeros)

print("Suma con bucle:", total)
print("Suma con sum():", total_sum)
