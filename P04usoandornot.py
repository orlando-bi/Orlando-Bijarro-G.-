#Orlando Bijarro Galicia
edad = int(input("Ingresa tu edad: "))
tiene_credencial = input("¿Tienes credencial de estudiante? (s/n): ")

if edad >= 18 and tiene_credencial == "s":
    print("Eres mayor de edad y tienes credencial")

if edad < 18 or tiene_credencial == "s":
    print("tu eres menor de edad o tienes credencial")

if not (edad >= 18):
    print("No eres mayor de edad")