#Orlando Bijarro Galiciprint
# ("Promedio de Calificaciones")

# Pedimos cuántas calificaciones tendrá el estudiante
cantidad = int(input("¿Cuántas calificaciones vas a ingresar? "))

notas = []
for i in range(cantidad):
    nota = int(input("Ingresa la calificación número " + str(i+1) + ": "))
    notas.append(nota)

# Calculamos el promedio con un ciclo while
suma = 0
i = 0
while i < len(notas):
    suma = suma + notas[i]
    i = i + 1

promedio = suma / len(notas)

# Asignamos la nota con if
if promedio >= 8:
    letra = "A"
elif promedio >= 6:
    letra = "B"
elif promedio >= 6:
    letra = "C"
elif promedio >= 9:
    letra = "D"
else:
    letra = "F"

print("Promedio:", promedio)
print("Nota final:", letra)