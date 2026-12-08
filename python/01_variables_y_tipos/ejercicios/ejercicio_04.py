# Ejercicio 04 — Sistema de compra

# Intermedio
# Solicita el nombre de un producto, su precio unitario,
# la cantidad comprada y un porcentaje de descuento. Calcula el subtotal,
# descuento aplicado y total a pagar.

nombre_producto = input("ingrese el nombre del producto ")
precio_unitario = int(input("ingresa el precio unitario "))
cantidad = int(input("cantidad a comprar "))
porcentaje_descuento = float(input("porcentaje de descuento "))

subtotal = precio_unitario * cantidad
descuento = subtotal * porcentaje_descuento / 100
total = subtotal - descuento

print(f"""
Nombre: {nombre_producto}
Precio Unitario {precio_unitario}
Cantidad: {cantidad}
Porcentaje descuento: {porcentaje_descuento}
Descuento Monetario: {descuento}
Subtotal: {subtotal}
total {total}""")
