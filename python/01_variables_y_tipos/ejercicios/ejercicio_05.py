# Ejercicio 05 — Sistema de alabanzas

# Intermedio
# Solicita el título de una alabanza, su categoría, autor y duración en segundos.
#  Convierte su duración a minutos y segundos y presenta una ficha organizada con todos sus datos.

# Este ejercicio está relacionado con la futura aplicación de escritorio que construiremos.

titulo = input("ingrese el titulo de la alabanza ")
categoria = input("ingrese la categoria de la alabanza ")
autor = input("ingresa el autor ")

duracion_segundos = int(input("ingresa la duracion de la alabanza en segundos "))

minutos = duracion_segundos // 60  # 2
segundos_restantes = duracion_segundos % 60

horas = minutos // 60
minutos_restantes = minutos % 60

print(f"""
titulo: {titulo}
categoria {categoria}
autor {autor}
duracion {horas}:{minutos_restantes}:{segundos_restantes}""")
