'''
    pedir al usuario que ingrese 20 numero repetidos y sin repetir, los almacene en una lista y luegue muestre la lista ordenada
    de menor a mayor, tambien nos diga cuantos son repetidos y cuantas veces se repitieron.
    separarlos entre pares e impares
'''
numeros = []

for i in range(20):
    n = int(input(f"Ingrese el número {i+1}: "))
    numeros.append(n)

numeros.sort()

pares = []
impares = []
for n in numeros:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

frecuencias = {}
for n in numeros:
    if n in frecuencias:
        frecuencias[n] += 1
    else:
        frecuencias[n] = 1

print("\nLista ordenada de menor a mayor:")
print(numeros)

print("\nNúmeros pares:")
print(pares)

print("\nNúmeros impares:")
print(impares)

print("\nConteo de repetidos:")
hay_repetidos = False
for n, cantidad in frecuencias.items():
    if cantidad > 1:
        print(f"El número {n} se repite {cantidad} veces")
        hay_repetidos = True

if not hay_repetidos:
    print("No hubo números repetidos.")