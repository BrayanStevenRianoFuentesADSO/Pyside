# Ejercicio 01 — Datos personales

# Fácil
# Solicita al usuario su nombre, edad y estatura.
# Muestra sus datos, el tipo de cada variable y la edad que tendrá dentro de cinco años.

nombre_usuario = input("Ingresa tu nombre ")
edad_usuario = int(input("Ingresa tu edad "))
estatura_usuario = float(input("Ingresa tu estatura "))

print(f"""
Nombre: {nombre_usuario} {type(nombre_usuario).__name__}
Edad {edad_usuario} {type(edad_usuario).__name__}
Estatura {estatura_usuario} {type(estatura_usuario).__name__}
Dentro de 5 años tendras {edad_usuario + 5} años""")
