
# Evaluación 01 - Variables, tipos de datos y operadores

## Información general

- Estudiante: Brayan Steven Riaño Fuentes
- Fecha: 07/12/2026
- Puntuación máxima: 100 puntos
- Puntuación mínima: 80 puntos
- Duración recomendada: 60-90 minutos

## Objetivo

Evaluar la comprensión y aplicación autónoma de los fundamentos de Python estudiados durante la clase 01.

## Parte 1. Variables y tipos de datos (10 puntos)

### Pregunta 1 (5 puntos)

Responde con tus propias palabras:

a. ¿Qué es una variable en Python?
b. ¿Qué significa que Python tenga tipado dinámico?
c. ¿Qué significa que Python tenga tipado fuerte?
d. ¿Una variable está obligada a cambiar su valor durante la ejecución?
e. ¿Para qué sirven las anotaciones de tipo? ¿Son obligatorias?

### Pregunta 2 (5 puntos)

Identifica el tipo de dato de cada variable y explica qué representa.

```python
cantidad = 25
codigo = "00125"
temperatura = -3.5
disponible = False
descripcion = None
```

Explica por qué podría ser conveniente almacenar el código como una cadena de texto en lugar de un número entero.

## Parte 2. Tipado y conversiones (10 puntos)

### Pregunta 3 (5 puntos)

Indica el valor y el tipo de dato que produce cada expresión.

```python
a = int("42")
b = float("8.5")
c = str(250)
d = bool(0)
e = bool("False")
```

Justifica especialmente el resultado de la variable e.

### Pregunta 4 (5 puntos)

Analiza el siguiente código:

```python
precio = input("Ingrese el precio: ")
cantidad = input("Ingrese la cantidad: ")

total = precio * cantidad

print(f"Total: {total}")
```

Responde:

a. ¿Qué tipo de dato devuelve input()?
b. ¿Puede ejecutarse correctamente la multiplicación?
c. ¿Por qué ocurre el problema?
d. Reescribe el código para permitir precios decimales y cantidades enteras.
e. ¿Qué ocurriría si el usuario escribiera "hola" como precio en el código corregido?

No es necesario implementar manejo de excepciones.

## Parte 3. Operadores (10 puntos)

### Pregunta 5 (5 puntos)

Escribe el resultado exacto de cada operación sin ejecutar el código.

```python
a = 17
b = 4

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(b ** 2)
print(2 + 3 * 4)
print((2 + 3) * 4)
print(-17 // 4)
```

Explica la diferencia entre /, // y %.

### Pregunta 6 (5 puntos)

Analiza el siguiente código:

```python
edad = 19
saldo = 50000
precio = 65000
activo = True

print(edad >= 18)
print(saldo == precio)
print(saldo != precio)
print(edad >= 18 and saldo >= precio)
print(saldo >= precio or activo)
print(not activo)
print(edad < 18 or not activo)
```

Escribe el resultado de cada print.

Explica las diferencias entre:

- = y ==
- and y or
- not y !=

## Parte 4. Ejercicio práctico 01 (15 puntos)

### Registro de un producto

Archivo: ejercicios/ejercicio_01.py

Desarrolla un programa que solicite los siguientes datos:

- Nombre del producto.
- Código del producto.
- Cantidad disponible.
- Peso unitario en kilogramos.
- Precio unitario.

El programa debe calcular:

- Peso total de todos los productos.
- Valor total del inventario.
- Si existe al menos una unidad disponible, representado mediante un booleano.

Requerimientos:

1. Utilizar tipos de datos adecuados.
2. Conservar los ceros iniciales del código.
3. Permitir pesos y precios decimales.
4. Utilizar una expresión de comparación para determinar la disponibilidad.
5. Mostrar toda la información mediante f-strings.
6. Mostrar los valores de peso y precio con dos decimales.
7. Utilizar nombres descriptivos y snake_case.

Ejemplo de ejecución:

```text
Nombre del producto: Arroz
Codigo: 00042
Cantidad disponible: 8
Peso unitario: 0.75
Precio unitario: 3500.50

--- INFORMACION DEL PRODUCTO ---

Producto: Arroz
Codigo: 00042
Cantidad: 8
Peso unitario: 0.75 kg
Precio unitario: $3500.50
Peso total: 6.00 kg
Valor total: $28004.00
Disponible: True
```

Casos de prueba:

| Codigo | Cantidad | Peso unitario | Precio |
|---|---:|---:|---:|
| 00042 | 8 | 0.75 | 3500.50 |
| 00001 | 0 | 1.5 | 2000 |
| 00125 | 3 | 2.25 | 1500.75 |

Utiliza cualquier nombre de producto para las pruebas.

Criterios de evaluación:

- Variables, tipos y conversiones: 5 puntos.
- Operaciones y disponibilidad: 5 puntos.
- Presentación y buenas prácticas: 5 puntos.

## Parte 5. Ejercicio práctico 02 (15 puntos)

### Consumo de combustible

Archivo: ejercicios/ejercicio_02.py

Desarrolla un programa que calcule el consumo y los gastos de combustible de un viaje.

Solicita:

- Distancia del viaje en kilómetros.
- Rendimiento del vehículo en kilómetros por litro.
- Precio de un litro de combustible.
- Cantidad de viajeros.

Calcula:

1. Cantidad de litros necesarios.
2. Costo total del combustible.
3. Costo de combustible por viajero.

El programa debe aceptar cantidades decimales cuando corresponda.

Muestra los resultados con dos decimales utilizando f-strings.

Supón que la distancia es mayor o igual a cero y que el rendimiento y la cantidad de viajeros son mayores que cero.

Ejemplo:

```text
Distancia: 240
Rendimiento: 12
Precio por litro: 4500
Cantidad de viajeros: 4

--- RESULTADO DEL VIAJE ---

Combustible necesario: 20.00 litros
Costo total: $90000.00
Costo por viajero: $22500.00
```

Casos de prueba:

| Distancia | Rendimiento | Precio | Viajeros |
|---:|---:|---:|---:|
| 240 | 12 | 4500 | 4 |
| 100 | 8 | 4200 | 2 |
| 85.5 | 9.5 | 3900.50 | 3 |
| 0 | 12 | 4500 | 1 |

Criterios de evaluación:

- Variables y conversiones: 4 puntos.
- Cálculos correctos: 7 puntos.
- Presentación y buenas prácticas: 4 puntos.

## Parte 6. Ejercicio práctico 03 (20 puntos)

### Distribución de productos

Archivo: ejercicios/ejercicio_03.py

Una bodega necesita organizar productos en cajas.

Solicita:

- Cantidad total de productos.
- Capacidad de productos por caja.
- Precio individual de cada producto.

Calcula:

1. Cantidad de cajas completamente llenas.
2. Cantidad de productos sobrantes.
3. Cantidad total de cajas necesarias para guardar todos los productos, incluyendo una caja adicional cuando existan sobrantes.
4. Valor total de los productos almacenados.
5. Si todos los productos caben exactamente en cajas completas, representado mediante un booleano.

Restricciones:

- No utilizar condicionales.
- No utilizar ciclos.
- No utilizar librerías externas.
- Resolver la distribución mediante operadores y conversiones estudiados.
- Supón que la cantidad de productos es mayor o igual a cero y que la capacidad de cada caja es mayor que cero.

Ejemplo:

```text
Cantidad de productos: 157
Capacidad por caja: 12
Precio individual: 2500

--- DISTRIBUCION ---

Cajas completas: 13
Productos sobrantes: 1
Cajas necesarias: 14
Valor total: $392500.00
Distribucion exacta: False
```

Casos de prueba:

| Productos | Capacidad | Precio individual |
|---:|---:|---:|
| 157 | 12 | 2500 |
| 120 | 12 | 1500 |
| 5 | 10 | 2000 |
| 0 | 12 | 500 |
| 37 | 8 | 1250.50 |

Criterios de evaluación:

- Variables y tipos de datos: 3 puntos.
- Cajas completas y sobrantes: 5 puntos.
- Total de cajas necesarias: 5 puntos.
- Valor total y expresión booleana: 4 puntos.
- Legibilidad y presentación: 3 puntos.

## Parte 7. Ejercicio práctico 04 (20 puntos)

### Validación de acceso a un evento

Archivo: ejercicios/ejercicio_04.py

Un evento necesita comprobar si una persona cumple los requisitos para ingresar.

Solicita:

- Nombre de la persona.
- Edad.
- Dinero disponible.
- Precio de la entrada.
- Si tiene una invitación especial (si/no).
- Si está suspendida del evento (si/no).

Reglas de acceso:

1. La persona debe tener al menos 18 años.
2. Debe tener suficiente dinero para pagar la entrada o contar con una invitación especial.
3. No debe estar suspendida.
4. Las tres condiciones anteriores deben cumplirse.

Convierte las respuestas si/no en valores booleanos utilizando comparaciones.

Supón que el usuario siempre escribe si o no en minúsculas.

El programa debe mostrar:

- Nombre de la persona.
- Si cumple el requisito de edad.
- Si tiene dinero suficiente.
- Si posee una invitación.
- Si está suspendida.
- Si tiene permitido ingresar.

No utilizar if, elif, else ni ciclos.

El resultado del acceso debe obtenerse mediante operadores de comparación y operadores lógicos.

Ejemplo:

```text
Nombre: Luis
Edad: 20
Dinero disponible: 15000
Precio de entrada: 30000
Tiene invitacion: si
Esta suspendido: no

--- VALIDACION DE ACCESO ---

Nombre: Luis
Cumple edad minima: True
Dinero suficiente: False
Tiene invitacion: True
Suspendido: False
Acceso permitido: True
```

Casos de prueba:

| Edad | Dinero | Entrada | Invitacion | Suspendido |
|---:|---:|---:|---|---|
| 20 | 50000 | 30000 | no | no |
| 20 | 15000 | 30000 | si | no |
| 17 | 50000 | 30000 | si | no |
| 25 | 50000 | 30000 | si | si |
| 20 | 10000 | 30000 | no | no |
| 18 | 30000 | 30000 | no | no |

Utiliza cualquier nombre para las pruebas.

Criterios de evaluación:

- Variables, entradas y conversiones: 4 puntos.
- Conversión de respuestas a booleanos: 4 puntos.
- Operadores de comparación: 4 puntos.
- Lógica de acceso: 5 puntos.
- Presentación y buenas prácticas: 3 puntos.

## Entrega

- Responder las seis preguntas teóricas en respuestas.md.
- Resolver los cuatro ejercicios en sus archivos correspondientes.
- Comprobar todos los casos de prueba.
- Registrar el tiempo empleado.
- Completar la autoevaluación.
- Dejar resultados.md vacío.
- Realizar commit y push en la rama learning.

## Aprobación

- Puntuación mínima general: 80/100.
- Puntuación mínima práctica: 53/70.
