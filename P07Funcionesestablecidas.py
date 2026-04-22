#Orlando Bijarro Galicia

# Ejemplos básicos de funciones ya establecidas en Python

# 1. Función len(): Devuelve la longitud de una lista, cadena o tupla
lista = [1, 2, 3, 4, 5]
cadena = "Hola Mundo"
print("Longitud de la lista:", len(lista))  # Salida: 5
print("Longitud de la cadena:", len(cadena))  # Salida: 10

# 2. Función sum(): Suma los elementos de una lista o iterable numérico
numeros = [10, 20, 30, 40]
print("Suma de la lista:", sum(numeros))  # Salida: 100

# 3. Función max(): Devuelve el valor máximo de una lista
print("Máximo de la lista:", max(numeros))  # Salida: 40

# 4. Función min(): Devuelve el valor mínimo de una lista
print("Mínimo de la lista:", min(numeros))  # Salida: 10

# 5. Función abs(): Devuelve el valor absoluto de un número
numero_negativo = -15
print("Valor absoluto de -15:", abs(numero_negativo))  # Salida: 15

# 6. Función type(): Devuelve el tipo de dato de un objeto
variable = 42
print("Tipo de dato de 42:", type(variable))  # Salida: <class 'int'>

# 7. Funciones de conversión: int(), float(), str()
numero_str = "123"
numero_int = int(numero_str)
numero_float = float(numero_str)
print("Convertir '123' a int:", numero_int)  # Salida: 123
print("Convertir '123' a float:", numero_float)  # Salida: 123.0
print("Convertir 123 a str:", str(123))  # Salida: '123'

# 8. Función input(): Lee entrada del usuario
# nombre = input("Ingresa tu nombre: ")
# print("Hola,", nombre)

# 9. Función print(): Imprime en la consola (ya usado arriba)

# 10. Función range(): Crea una secuencia de números (útil en bucles)
for i in range(5):
    print("Número:", i)  # Salida: 0, 1, 2, 3, 4