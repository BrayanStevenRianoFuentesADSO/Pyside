nombre_producto = input("nombre: ")
codigo_producto = input("codigo: ")
cantidad = int(input("Cantidad: "))
peso_unitario = float(input("Peso unitario: "))
precio_unitario = float(input("Precio unitario "))

peso_total = peso_unitario * cantidad
precio_total = precio_unitario * cantidad
disponible = cantidad > 0

print(f"""

nombre: {nombre_producto}
codigo: {codigo_producto}
disponible: {disponible}
peso unitario {peso_unitario:.2f}
peso total {peso_total:.2f}
precio unitario {precio_unitario:.2f}
precio total {precio_total:2f}

""")
