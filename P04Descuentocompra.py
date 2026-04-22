#Orlando Bijarro Galicia
# Sistema de descuento en compras
# Este programa calcula el descuento basado en el monto de la compra

def calcular_descuento(monto):
    if monto > 1000:
        descuento = monto * 0.10  # 10% de descuento
    elif monto > 500:
        descuento = monto * 0.05  # 5% de descuento
    else:
        descuento = 0  # Sin descuento

    total = monto - descuento
    return descuento, total

# Programa principal
print("Sistema de Descuento en Compras")
monto_compra = float(input("Ingrese el monto de la compra: "))

descuento, total = calcular_descuento(monto_compra)

print(f"Monto original: ${monto_compra:.2f}")
print(f"Descuento aplicado: ${descuento:.2f}")
print(f"Total a pagar: ${total:.2f}")