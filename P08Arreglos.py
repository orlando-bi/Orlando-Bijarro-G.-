#Orlando Bijarro Galicia
numeros = [10, 20, 30, 40, 50]

# Acceder a elementos
print(numeros[0])   # Primer elemento: 10
print(numeros[-1])  # Último elemento: 50

# Modificar un valor
numeros[2] = 99
print(numeros) 

# Agregar un nuevo elemento
numeros.append(60)
print(numeros) 
# Recorrer el arreglo
for n in numeros:
    print(n)