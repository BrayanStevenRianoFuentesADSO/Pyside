
# Respuestas - Prueba diagnóstica

- Estudiante: Brayan Steven Riaño Fuentes
- Fecha: 05/12/2026
- Tiempo empleado:

## Pregunta 1

una variable es un dato representado por un nombre que debe tener un tipo, y puede o no estar inicializada o tener un valor, importante, como es variable su valor puede cambiar, es decir su valor no puede np mantenerse estatico a lo largo del codigo

int: indica que la variable guarda un valor numerico entero (1, 2, 1500)
float: valor numerico con decimales (5.3, 2.9, 1500.6)
str: cadena de texto, va definida con comillas o comillas simples ("hola mundo", "resultado", "mensaje recibido")
bool: puede tener uno de dos valores falso o verdadero
Nonetype: no lo se, no estoy seguro

## Pregunta 2

el codigo imprimira

15 (a es un entero y b es transformado en entero tambien en el print por el int(b) entonces se suman)
105 (el 10 se transforma a string en el print y al usar el + no se suman sus valores sino se suman como cadena de texto)
3.333 (se divide 10 en 3)
2.15 (es como decir la raiz cubica de 10? de esta no estoy seguro, pero creo que como con el ** que es la potencia esta es la raiz)
1 (el modulo o residuo que queda de dividir 10 en 3)

## Pregunta 3

tenemos

edad = input("ingresa...")

falta indicarle que es un entero por que el input por defecto recibe un string

deberia ser 

edad = int(input("ingresa..."))

## Pregunta 4
el codigo imprimira 

1
2
4
5

el continue lo que hace es que si se cumple la condicion repita el flujo, no es detenerlo, es evitar que siga e iniciar desde donde iba, en cambio el break es para detenerlo cuando se cumpla la condicion, eso creo, con el continue no estoy tan seguro

## Pregunta 5

lista: guarda datos, pueden ser de cualquier tipo si no estoy mal, string, int, float booleanos lista=[1,2,2,"hola", True] lo usaria para guardar por ejemplo, calificaciones de cierto estudiante, se pueden repetir, ser de distintos tipos y pueden ser editadas
tupla: no estoy seguro, pero creo que era como una lista solo que una vez creada no se podia modificar, eliminar ningun dato (no recuerdo su sintaxis, no estoy seguro)
diccionario: coleccion que guarda clave y valor diccionario={estudiante: "Luis", calificacion: 9.2}
conjunto o set: parecido a una lista pero no permite guardar datos repetidos, como dos ints con el mismo valor set=(1,2,5,True) (tampoco estoy muy seguro de su sintaxis)


## Pregunta 6

a. el programa imprime 15
b. creo que el parametro es cuando ponemos una variable dentro de los parentesis de la funcion pero sin definirle un valor, es decir, espera a que hagamos algo con el y lo definamos despues y el argumento si lleva definido un valor (no estoy seguro si obligatoriamente debe ir en los parentesis o no, tampoco estoy seguro o no sabia que se le podia dar valor a la variable directo en el parentesis) 
c. el return devuelve un valor, es el resultado de la funcion pero no necesariamente imprime el resultado, solo lo guarda, el print muestra algo en consola

d. daria un error por que la funcion espera el argumento que se le solicito, al llamarla y no poner nada intenta ejecutarse pero no termina
## Pregunta 7

no se si en python es igual que en java pero por lo que entiendo una clase es como una plantilla que puede llevar datos, procesos o metodos, hacer tareas, representa lo que hara algo, tiene sus datos, su funcionamiento y demas

un objeto es lo que se construye a partir de la clase, ejemplo

clase animal
    hacer sonido

objeto perro 
    ladrar

(no conozco su sintaxis en python)

un atributo un dato de esa clase

ejemplo del perro, raza

un metodo es como una funcion, es un bloque de codigo que ejecuta una accion, pero no se si es igual que en java que no puede devolver un valor, unicamente procesa datos

(esta no la se) - Para qué sirven __init__ y self en Python.

## Pregunta 8

a. imprimira 
sonido
Guau

b. perro es un objeto creado a partir de la clase animal, con su metodo hablar
c.herencia? (no estoy seguro)
d. habra un error por que si no estoy mal, los objetos deben tener los mismos metodos que sus plantillas o clases

## Pregunta 9

a. imprimira
Dato incorrecto
Proceso finalizado

b. analiza un bloque de codigo, intenta ejecutarlo en busca de algun error
c. es la excepcion, ahi definimos el error que queremos capturar y como actuara el programa frente a , se usa para que no se rompa el programa si aparece un error
d. es lo que se hara cuando ya se haya analizado todo el codigo, de errores o no, cuando termine el try se va a mostrar
e. el programa da un error y se rompe o se detiene

## Pregunta 10

los modulos son bloques de codigo separados en archivos independientes que sirven para separar responsabilidades y que el codigo sea mas legible y no tan extenso, se deben importar para poder usarlos en otros archivos y que los pueda tomar

para usarlo se usa algo como (no estoy muy seguro)

from operaciones.py import multiplicar

print(multiplicar(4,5))

## Pregunta 11

no se para que sire ese bloque de codigo

(if __name__ == "__main__":
    main())

no se cual es la diferencia, solo se que podemos usa sus funciones o variables en otro archivo como si fueran suyas


## Pregunta 12


no entendi muy bien el ejercicio pero creo que es mejor imprimir a que corresponde ese resultado si estamos mostrando el precio de una compra

como print(f"el precio de la compra es {a,b}")


## Autoevaluación

### ¿Qué temas considero que domino?

variables y tipos de datos
### ¿Qué temas me resultaron difíciles?

poo en python, no conozco la sintaxis
### ¿Qué temas desconozco?
sintaxis de poo en python eso de __name__ nunca lo habia visto, y no recuerdo muy bien como se importaban o usaban los modulos

### ¿Qué dificultades tuve durante los ejercicios prácticos?
desconozco cuales son muchas malas y buenas practicas, y olvide muchas cosas referentes a sintaxis y funcionamiento