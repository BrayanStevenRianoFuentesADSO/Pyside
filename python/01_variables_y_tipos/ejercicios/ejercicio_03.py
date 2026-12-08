# Ejercicio 03 — Conversor de tiempo

# Intermedio
# Solicita una cantidad de segundos y conviértela en horas, minutos y segundos restantes.

segundos = int(input("Ingresa la cantidad de segundos a convertir "))

minutos = segundos // 60  # 2
segundos_restantes = segundos % 60

horas = minutos // 60
minutos_restantes = minutos % 60

print(f"""

horas: {horas}
minutos: {minutos_restantes}
segundos {segundos_restantes}""")
