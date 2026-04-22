#Orlando Bijarro Galicia

# Ejemplo de ciclo while en Python
# Este programa demuestra el uso de un ciclo while para contar hasta 10

print("Ejemplo de ciclo while:")
contador = 0
while contador <=10:
    print(f"Número: {contador}")
    contador += 1

# Otro ejemplo: pedir números hasta que se ingrese 0
print("\nIngresa números (0 para salir):")
numero = int(input("Número: "))
while numero != 0:
    print(f"Ingresaste: {numero}")
    numero = int(input("Número: "))
print("Fin del programa.")