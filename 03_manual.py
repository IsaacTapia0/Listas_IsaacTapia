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


# Solicitar 8 números al usuario
numeros = []
for i in range(8):
    valor = int(input(f"Número {i+1}: "))
    numeros.append(valor)

# Calcular y mostrar máximo y mínimo
mayor_manual = maximo_manual(numeros)
menor_manual = minimo_manual(numeros)

print("Mayor (manual):", mayor_manual)
print("Menor (manual):", menor_manual)
