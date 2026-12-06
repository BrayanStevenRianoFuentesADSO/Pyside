class Alabanza:
    def __init__(self, nombre, categoria, duracion):
        if type(duracion) is not int or duracion <= 0:
            raise ValueError("La duracion debe ser un entero mayor que cero.")

        self.nombre = nombre
        self.categoria = categoria
        self.duracion = duracion

    def mostrar_informacion(self):
        return (
            f"Nombre: {self.nombre}\n"
            f"Categoria: {self.categoria}\n"
            f"Duracion: {self.duracion} segundos"
        )

    def cambiar_categoria(self, categoria):
        self.categoria = categoria


def main():
    primera_alabanza = Alabanza("Alabanza A", "Adoracion", 180)

    try:
        nombre = input("Ingrese el nombre: ")
        categoria = input("Ingrese la categoria: ")
        duracion = int(input("Ingrese la duracion en segundos: "))

        segunda_alabanza = Alabanza(nombre, categoria, duracion)

    except ValueError as error:
        print(f"Error: {error}")
        return

    print(primera_alabanza.mostrar_informacion())
    print(segunda_alabanza.mostrar_informacion())

    primera_alabanza.cambiar_categoria("Gratitud")

    print(primera_alabanza.mostrar_informacion())


if __name__ == "__main__":
    main()