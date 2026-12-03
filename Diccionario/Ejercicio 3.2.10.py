
def main():

    """
    ¿Qué representa el NIF y por qué debe ser la clave exterior?

    ¿Por qué los datos de un cliente forman otro diccionario en vez de una cadena larga con separadores?

    ¿Cómo consultarías un NIF inexistente sin encadenar un KeyError?

    """

    datos_cliente: dict = {}
    fin: bool = False

    while fin != True:
        decision: str = input("A(añadir), P(Mostrar listado), F(finalizar proceso): ").upper()

        if decision == "F":
            return False

        elif decision == "A":

            nif: str = input("Introduce un NIF: ")

            if nif not in datos_cliente:

                datos_cliente[nif] = {}

                nombre: str = input("Nombre: ").title()
                email: str = input("Email: ")
                preferente: str = input("Preferente (S o N): ").upper()

                datos_cliente[nif] = {
                    "nombre": nombre,
                    "email": email,
                    "preferente": preferente
                }

                print(f"Cliente {nombre} añadido.")

            else:
                verificacion: str = input(
                    "Este NIF ya existe. ¿Quieres sobrescribirlo (S/N)?: "
                ).upper()

                if verificacion == "S":

                    nombre: str = input("Nombre: ").title()
                    email: str = input("Email: ")
                    preferente: str = input("Preferente (S o N): ").upper()

                    datos_cliente[nif] = {
                        "nombre": nombre,
                        "email": email,
                        "preferente": preferente
                    }

                    print(f"Cliente {nombre} actualizado.")

                else:
                    print("No se ha modificado el cliente.")

        elif decision == "P":

            print("Clientes preferentes:")

            for nif, datos in datos_cliente.items():
                if datos["preferente"] == "S":
                    print(f"{nif} - {datos['nombre']}")


if __name__ == "__main__":
    main()
