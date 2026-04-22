#Orlando Bijarro Galicia

# Ejemplo de uso de listas en Python
# Este programa demuestra operaciones básicas con listas

# Crear una lista
frutas = ["manzana", "banana", "naranja"]
print("Lista inicial de frutas:", frutas)

# Agregar elementos
frutas.append("uva")
print("Después de agregar uva:", frutas)

# Insertar en una posición específica
frutas.insert(1, "pera")
print("Después de insertar pera en posición 1:", frutas)

# Eliminar un elemento
frutas.remove("banana")
print("Después de eliminar banana:", frutas)

# Acceder a elementos
print("Primer elemento:", frutas[0])
print("Último elemento:", frutas[-1])

# Iterar sobre la lista
print("Frutas en la lista:")
for fruta in frutas:
    print(f"- {fruta}")

# Longitud de la lista
print(f"Número total de frutas: {len(frutas)}")