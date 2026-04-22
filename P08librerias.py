#Orlando Bijarro Galicia

# 1. Librería math: Para operaciones matemáticas
import math

print("Raíz cuadrada de 16:", math.sqrt(16))  # Salida: 4.0
print("Valor de pi:", math.pi)  # Salida: 3.141592653589793
print("Seno de 90 grados (en radianes):", math.sin(math.radians(90)))  # Salida: 1.0

# 2. Librería random: Para generar números aleatorios
import random

print("Número aleatorio entre 1 y 10:", random.randint(1, 10))
lista = ['manzana', 'banana', 'cereza']
print("Elemento aleatorio de la lista:", random.choice(lista))

# 3. Librería os: Para interactuar con el sistema operativo
import os

print("Directorio actual:", os.getcwd())
print("Archivos en el directorio actual:", os.listdir('.'))

# 4. Librería sys: Para interactuar con el intérprete de Python
import sys

print("Versión de Python:", sys.version)
print("Argumentos de línea de comandos:", sys.argv)

# 5. Librería json: Para trabajar con datos JSON
import json

datos = {'nombre': 'Juan', 'edad': 30, 'ciudad': 'Madrid'}
json_str = json.dumps(datos)  # Convertir a cadena JSON
print("Datos en JSON:", json_str)

datos_recuperados = json.loads(json_str)  # Convertir de vuelta a diccionario
print("Datos recuperados:", datos_recuperados)