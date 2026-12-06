
# Correcciones - Prueba diagnóstica

## Pregunta 1 - Variables y tipos de datos

Calificación: 3.5/5

Una variable en Python es un nombre que hace referencia a un objeto.

Python utiliza tipado dinámico, por lo que no es obligatorio declarar explícitamente el tipo de una variable.

Una variable puede mantener el mismo valor durante toda la ejecución. No está obligada a cambiar.

Ejemplos:

```python
edad = 20
precio = 15.5
nombre = "Brayan"
activo = True
resultado = None
```

- int: números enteros.
- float: números de punto flotante.
- str: cadenas de texto.
- bool: valores True o False.
- NoneType: tipo del objeto None, que representa habitualmente la ausencia de un valor.

## Pregunta 2 - Operadores

Calificación: 3.5/5

Resultado correcto:

```text
15
105
3.3333333333333335
3
1
```

- +: suma numérica o concatenación de cadenas.
- /: división.
- //: división de piso.
- %: residuo de la división.
- **: potenciación.

El operador // no calcula raíces.

Por ejemplo:

```python
print(10 // 3)
print(27 ** (1 / 3))
```

El primer resultado es 3 y el segundo representa aproximadamente la raíz cúbica de 27.

La división de piso redondea hacia menos infinito, no necesariamente hacia cero.

## Pregunta 3 - Conversión de datos

Calificación: 5/5

La respuesta fue correcta.

input() devuelve una cadena de texto.

Comparar directamente una cadena con un entero mediante >= produce un TypeError.

Código corregido:

```python
edad = int(input("Ingrese su edad: "))

if edad >= 18:
    print("Mayor de edad")
else:
    print("Menor de edad")
```

Para un programa real sería recomendable validar entradas que no puedan convertirse a entero.

## Pregunta 4 - Ciclos

Calificación: 4.5/5

Resultado correcto:

```text
1
2
4
5
```

- continue: omite el resto de la iteración actual y continúa con la siguiente.
- break: termina inmediatamente el ciclo en el que se ejecuta.

continue no reinicia completamente el ciclo.

## Pregunta 5 - Colecciones

Calificación: 3.5/5

### Lista

Colección ordenada y mutable que permite elementos repetidos.

```python
calificaciones = [4.5, 3.8, 5.0]
```

Uso: almacenar calificaciones de estudiantes.

### Tupla

Colección ordenada que no permite reasignar, agregar ni eliminar directamente sus elementos.

```python
coordenadas = (10, 20)
```

Uso: representar coordenadas fijas.

### Diccionario

Colección de pares clave-valor.

```python
estudiante = {
    "nombre": "Luis",
    "calificacion": 4.5
}
```

Uso: almacenar información relacionada con un estudiante.

Las claves de texto deben escribirse entre comillas si se quieren representar como cadenas literales.

### Conjunto

Colección de elementos únicos que no garantiza un orden de recorrido determinado.

```python
categorias = {"Adoracion", "Jubilo", "Gratitud"}
```

Uso: almacenar categorías sin duplicados.

Un conjunto no vacío puede crearse mediante llaves.

Los paréntesis utilizados en la respuesta original creaban una tupla, no un conjunto.

## Pregunta 6 - Funciones

Calificación: 4/5

El resultado correcto es 15.

```python
def sumar(a, b=5):
    return a + b

resultado = sumar(10)
```

- Parámetro: nombre definido en la declaración de una función.
- Argumento: valor proporcionado al llamar una función.
- Parámetro con valor predeterminado: permite omitir el argumento correspondiente.
- return: finaliza la función y devuelve un valor al código que la llamó.
- print: muestra información, normalmente en la consola.

En este caso, a y b son parámetros.

10 es el argumento proporcionado para a.

b tiene un valor predeterminado de 5.

Si se ejecuta sumar() sin argumentos, se produce un TypeError porque falta el argumento obligatorio a. El cuerpo de la función no llega a ejecutarse.

## Pregunta 7 - Programación orientada a objetos

Calificación: 3/5

- Clase: estructura que define atributos y comportamientos.
- Objeto: instancia de una clase.
- Atributo: dato asociado a un objeto o clase.
- Método: función definida dentro de una clase que puede realizar operaciones y devolver valores.
- __init__: método especial utilizado habitualmente para inicializar una instancia.
- self: referencia a la instancia que está utilizando el método.

Ejemplo:

```python
class Perro:
    def __init__(self, nombre):
        self.nombre = nombre

    def ladrar(self):
        return "Guau"

perro = Perro("Max")

print(perro.nombre)
print(perro.ladrar())
```

Los métodos pueden devolver valores tanto en Python como en Java.

En Java, los métodos declarados como void son los que no devuelven un valor.

## Pregunta 8 - Herencia y polimorfismo

Calificación: 1.5/5

Resultado correcto:

```text
Sonido
Guau
```

Animal es una clase padre o superclase.

Perro es una clase hija o subclase que hereda de Animal.

```python
perro = Perro()
```

perro es una instancia de Perro, no la clase hija en sí misma.

La clase Perro sobrescribe el método hablar de Animal.

Esta sobrescritura permite que distintos objetos respondan de manera diferente a la misma llamada, lo que ejemplifica el polimorfismo.

Si eliminamos el método hablar de Perro, no se produce un error.

Perro utilizará el método heredado de Animal.

El resultado sería:

```text
Sonido
Sonido
```

## Pregunta 9 - Excepciones

Calificación: 4.5/5

Resultado correcto:

```text
Dato incorrecto
Proceso finalizado
```

- try: ejecuta un bloque de código que puede producir excepciones.
- except: captura y maneja determinadas excepciones.
- finally: ejecuta un bloque de código cuando se abandona la estructura try, independientemente de si se produjo una excepción en condiciones normales.

Si eliminamos except, finally se ejecutará igualmente.

Después se propagará el ValueError y, si nadie lo captura, el programa terminará mostrando un traceback.

## Pregunta 10 - Modularización

Calificación: 3/5

Un módulo de Python es una unidad de código importable. Habitualmente puede ser un archivo con extensión .py.

Archivo operaciones.py:

```python
def multiplicar(a, b):
    return a * b
```

Archivo main.py:

```python
from operaciones import multiplicar

print(multiplicar(4, 5))
```

Resultado:

```text
20
```

No se debe escribir la extensión .py al importar un módulo de esta forma.

## Pregunta 11 - Punto de entrada

Calificación: 0.5/5

Python proporciona una variable especial llamada __name__.

Cuando ejecutamos directamente un archivo Python, su valor es "__main__".

Cuando importamos ese archivo como módulo, normalmente su valor corresponde al nombre del módulo.

```python
def main():
    print("Programa iniciado")


if __name__ == "__main__":
    main()
```

Esta condición evita que main() se ejecute automáticamente al importar el archivo.

El código ubicado fuera de esa condición puede ejecutarse durante la importación.

## Pregunta 12 - Buenas prácticas

Calificación: 0.5/5

Código corregido:

```python
def calcular_total(precio, cantidad):
    return precio * cantidad


precio = 100
cantidad = 3

print(calcular_total(precio, cantidad))
```

Resultado:

```text
300
```

Mejoras realizadas:

- Utilización de nombres descriptivos.
- Uso de snake_case para nombrar la función.
- Espacios adecuados entre operadores y parámetros.
- Separación visual de la función y el código principal.
- Eliminación de una variable intermedia innecesaria.
- Conservación del comportamiento original.

La respuesta original imprimía una tupla con los valores de las variables, no el resultado de la multiplicación.

## Conclusión

Es necesario reforzar la sintaxis y practicar la implementación de soluciones.

Las correcciones deben utilizarse como material de estudio y no como sustituto de los ejercicios desarrollados de manera autónoma.
