# Ejercicio 03 — Conversor de tiempo

# Intermedio
# Solicita una cantidad de segundos y conviértela en horas, minutos y segundos restantes.

horas=0
minutos=0
segundos = int(input("Ingresa la cantidad de segundos a convertir"))

segundos_contados=0


while segundos>0:
    segundos_contados+=1
    segundos-=1
    print(segundos_contados)

    if segundos_contados%60==0:
        segundos_contados=0
        minutos+=1
        
        print(f"minutos {minutos}")

    if minutos==60:
        minutos=0
        horas+=1

print(f"""
Horas: {horas}
Minutos: {minutos}
Segundos {segundos_contados}""")

#este ejercicio se me complico un poco por que cuando debia igualar los minutos o segundos a 0 lo hacia con == en lugar de = entonces nunca restaba
