def buscar_alabanzas(alabanzas, categoria):
    coincidencias = []

    for alabanza in alabanzas:
        if alabanza["categoria"].lower() == categoria.lower():
            coincidencias.append(alabanza)

    return coincidencias


def main():
    alabanzas = [
        {"id": 1, "nombre": "Alabanza A", "categoria": "Adoracion"},
        {"id": 2, "nombre": "Alabanza B", "categoria": "Jubilo"},
        {"id": 3, "nombre": "Alabanza C", "categoria": "Adoracion"},
        {"id": 4, "nombre": "Alabanza D", "categoria": "Gratitud"},
        {"id": 5, "nombre": "Alabanza E", "categoria": "Jubilo"},
    ]

    categoria = input("Ingrese una categoria: ")
    coincidencias = buscar_alabanzas(alabanzas, categoria)

    if coincidencias:
        print("\nAlabanzas encontradas:\n")

        for alabanza in coincidencias:
            print(alabanza["nombre"])
    else:
        print("No se encontraron alabanzas.")

    print(f"\nTotal: {len(coincidencias)}")


if __name__ == "__main__":
    main()