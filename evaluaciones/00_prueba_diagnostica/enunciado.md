
# Prueba diagnóstica

## Objetivo

Evaluar los conocimientos previos de Python y los fundamentos de programación necesarios para iniciar el aprendizaje de PySide6.

## Información

- Estudiante: Brayan Steven Riaño Fuentes
- Fecha: 05/12/2026
- Puntuación máxima: 100 puntos
- Duración recomendada: 60-90 minutos

## Parte 1. Fundamentos de Python (15 puntos)

### Pregunta 1 (5 puntos)

Explica qué es una variable y cuál es la diferencia entre los siguientes tipos de datos:

- int
- float
- str
- bool
- NoneType

Proporciona un ejemplo de cada uno.

### Pregunta 2 (5 puntos)

¿Qué imprimirá el siguiente código? Explica por qué.

```python
a = 10
b = "5"

print(a + int(b))
print(str(a) + b)
print(a / 3)
print(a // 3)
print(a % 3)
```

### Pregunta 3 (5 puntos)

¿Qué problema presenta el siguiente código?

```python
edad = input("Ingrese su edad: ")

if edad >= 18:
    print("Mayor de edad")
else:
    print("Menor de edad")
```

Identifica el error, explica su causa y escribe una versión corregida.

## Parte 2. Condicionales y ciclos (5 puntos)

### Pregunta 4 (5 puntos)

¿Qué imprimirá el siguiente código y por qué?

```python
for numero in range(1, 8):
    if numero == 3:
        continue

    if numero == 6:
        break

    print(numero)
```

Explica también la diferencia entre break y continue.

## Parte 3. Colecciones (5 puntos)

### Pregunta 5 (5 puntos)

Explica las diferencias entre:

- Lista
- Tupla
- Diccionario
- Conjunto (set)

Menciona una situación en la que utilizarías cada estructura.

## Parte 4. Funciones (5 puntos)

### Pregunta 6 (5 puntos)

Analiza el siguiente código:

```python
def sumar(a, b=5):
    return a + b

resultado = sumar(10)

print(resultado)
```

Responde:

a. ¿Qué imprime el programa?
b. ¿Qué diferencia existe entre un parámetro y un argumento?
c. ¿Qué diferencia existe entre return y print?
d. ¿Qué ocurriría si ejecutamos sumar() sin argumentos?

## Parte 5. Programación orientada a objetos (10 puntos)

### Pregunta 7 (5 puntos)

Explica con tus propias palabras:

- Qué es una clase.
- Qué es un objeto.
- Qué es un atributo.
- Qué es un método.
- Para qué sirven __init__ y self en Python.

### Pregunta 8 (5 puntos)

Analiza el siguiente código:

```python
class Animal:
    def hablar(self):
        return "Sonido"

class Perro(Animal):
    def hablar(self):
        return "Guau"

animal = Animal()
perro = Perro()

print(animal.hablar())
print(perro.hablar())
```

Responde:

a. ¿Qué imprime el código?
b. ¿Qué relación existe entre Animal y Perro?
c. ¿Qué concepto permite que ambas clases tengan diferentes implementaciones del método hablar?
d. ¿Qué ocurriría si eliminamos el método hablar de la clase Perro?

## Parte 6. Manejo de excepciones (5 puntos)

### Pregunta 9 (5 puntos)

Analiza el siguiente código:

```python
try:
    numero = int("hola")
    print(numero)
except ValueError:
    print("Dato incorrecto")
finally:
    print("Proceso finalizado")
```

Responde:

a. ¿Qué imprime el programa?
b. ¿Para qué sirve try?
c. ¿Para qué sirve except?
d. ¿Para qué sirve finally?
e. ¿Qué ocurriría si eliminamos el bloque except?

## Parte 7. Modularización e importaciones (10 puntos)

### Pregunta 10 (5 puntos)

Tenemos dos archivos ubicados en la misma carpeta.

operaciones.py:

```python
def multiplicar(a, b):
    return a * b
```

main.py:

```python
```

Escribe el código necesario para importar la función multiplicar desde main.py, multiplicar 4 por 5 e imprimir el resultado.

Explica qué es un módulo en Python.

### Pregunta 11 (5 puntos)

Explica para qué sirve la siguiente estructura:

```python
if __name__ == "__main__":
    main()
```

¿Cuál es la diferencia entre ejecutar directamente un archivo Python e importarlo desde otro archivo?

## Parte 8. Buenas prácticas (5 puntos)

### Pregunta 12 (5 puntos)

Analiza el siguiente código:

```python
def f(x,y):
    z=x*y
    return z

a=100
b=3

print(f(a,b))
```

Suponiendo que el programa calcula el precio total de una compra, reescríbelo aplicando buenas prácticas de legibilidad sin modificar su comportamiento.

Explica qué cambios realizaste y por qué.

## Parte 9. Ejercicio práctico 01 (20 puntos)

### Buscador de alabanzas

Archivo: ejercicios/ejercicio_01.py

Desarrolla un programa de consola que permita buscar alabanzas según su categoría.

Utiliza los siguientes datos:

| ID | Nombre | Categoría |
|---|---|---|
| 1 | Alabanza A | Adoracion |
| 2 | Alabanza B | Jubilo |
| 3 | Alabanza C | Adoracion |
| 4 | Alabanza D | Gratitud |
| 5 | Alabanza E | Jubilo |

Requerimientos:

1. Almacenar las cinco alabanzas en una lista de diccionarios.
2. Solicitar al usuario una categoría.
3. Crear una función que reciba la colección de alabanzas y la categoría.
4. La función debe retornar una lista con todas las alabanzas que pertenezcan a la categoría solicitada.
5. Mostrar los nombres de las alabanzas encontradas.
6. Mostrar la cantidad de coincidencias.
7. Mostrar un mensaje si no existen coincidencias.
8. La búsqueda no debe distinguir entre mayúsculas y minúsculas.
9. La función de búsqueda no debe solicitar datos ni imprimir resultados.

Ejemplo de ejecución:

```text
Ingrese una categoria: Adoracion

Alabanzas encontradas:

Alabanza A
Alabanza C

Total: 2
```

Casos que debes comprobar:

- Adoracion
- JUBILO
- Gratitud
- CategoriaInexistente
- Una entrada vacía

Criterios de evaluación:

- Condicionales y ciclos: 5 puntos.
- Manejo de colecciones: 5 puntos.
- Implementación y uso de funciones: 10 puntos.

## Parte 10. Ejercicio práctico 02 (20 puntos)

### Modelo de una alabanza

Archivo: ejercicios/ejercicio_02.py

Desarrolla un programa utilizando programación orientada a objetos.

Crea una clase llamada Alabanza que tenga los siguientes atributos:

- nombre
- categoria
- duracion

La duración representa la cantidad de segundos que dura la alabanza y debe ser un número entero mayor que cero.

Requerimientos:

1. Implementar un constructor que inicialice los atributos.
2. Implementar un método llamado mostrar_informacion que retorne un texto con los datos de la alabanza.
3. Implementar un método llamado cambiar_categoria que permita modificar la categoría de una alabanza.
4. El constructor debe rechazar duraciones menores o iguales a cero mediante una excepción ValueError.
5. Crear una primera alabanza con datos definidos directamente en el código.
6. Crear una segunda alabanza con datos solicitados al usuario.
7. Manejar mediante excepciones los errores de conversión y las duraciones inválidas ingresadas por el usuario.
8. Si los datos de la segunda alabanza son inválidos, mostrar un mensaje de error y finalizar normalmente sin un traceback.
9. Si los datos son válidos, mostrar la información de ambas alabanzas.
10. Cambiar la categoría de la primera alabanza y mostrar nuevamente su información.

Ejemplo del formato de información:

```text
Nombre: Alabanza A
Categoria: Adoracion
Duracion: 180 segundos
```

Casos que debes comprobar para la duración ingresada:

- 180
- 1
- 0
- -20
- hola
- 3.5
- Una entrada vacía

Criterios de evaluación:

- Constructor y atributos: 5 puntos.
- Implementación de métodos: 5 puntos.
- Creación y manipulación de objetos: 5 puntos.
- Manejo de excepciones y validaciones: 5 puntos.

## Entrega

Las respuestas teóricas deberán estar en respuestas.md.

Los ejercicios prácticos deberán estar en sus respectivos archivos Python.

No modificar el archivo resultados.md hasta recibir la calificación.

La nota máxima de la evaluación es de 100 puntos.
