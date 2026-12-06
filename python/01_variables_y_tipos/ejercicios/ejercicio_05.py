# Ejercicio 05 — Sistema de alabanzas

# Intermedio
# Solicita el título de una alabanza, su categoría, autor y duración en segundos.
#  Convierte su duración a minutos y segundos y presenta una ficha organizada con todos sus datos.

# Este ejercicio está relacionado con la futura aplicación de escritorio que construiremos.

titulo=input("ingrese el titulo de la alabanza ")
categoria=input("ingrese la categoria de la alabanza ")
autor=input("ingresa el autor ")

duracion_segundos=int(input("ingresa la duracion de la alabanza en segundos "))
segundos_transcurridos=0

minutos=0
horas=0

while duracion_segundos>0:

    duracion_segundos-=1
    segundos_transcurridos+=1

    if segundos_transcurridos==60:
        segundos_transcurridos=0
        minutos+=1

    if minutos==60:
        minutos=0
        horas+=1

print(f"""
titulo: {titulo}
categoria {categoria}
autor {autor}
duracion {horas}:{minutos}:{segundos_transcurridos}""")