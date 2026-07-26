# Invertir una lista manualmente

def invertir_manual(lista):
    """Invierte el orden de los elementos sin usar reverse() o [::-1]."""
    invertida = []
    for i in range(len(lista) - 1, -1, -1):
        invertida.append(lista[i])
    return invertida


# Solicitar 6 números al usuario
numeros = []
for i in range(6):
    valor = int(input(f"Número {i+1}: "))
    numeros.append(valor)

# Mostrar lista original e invertida
print("Original:", numeros)

invertida = invertir_manual(numeros)
print("Invertida:", invertida)
