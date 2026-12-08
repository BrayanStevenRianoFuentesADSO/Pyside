# Ejercicio 02 — Calculadora aritmética

# Fácil
# Solicita dos números enteros y muestra el resultado de los siete operadores aritméticos estudiados.
# Puedes asumir que el segundo número es distinto de cero.

num1 = int(input("Ingresa el primer numero "))
num2 = int(input("Ingresa el segundo numero "))

print(f"""
suma: {num1 + num2}
resta: {num1 - num2}
multiplicacion: {num1 * num2}
division: {num1 / num2}
division entera: {num1 // num2}
modulo: {num1 % num2}
potencia: {num1**num2}""")
