def main():

    """
    ¿Qué ventajas tiene consultar persona["telefono"] frente a mantener una variable distinta para cada dato?

    ¿Por qué el teléfono debe ser una cadena y no un entero?
    
    Si la persona no proporciona dirección, ¿devolverías None, un texto por defecto o rechazarías la ficha? Explica la decisión.
    
    """

    nombre:str = input("")
    edad:int = int(input(""))
    direccion:str = input("")
    telefono:str = input("")

    persona = {"Nombre": nombre, "Edad": edad, "Direccion": direccion, "Telefono": telefono}

    print(f"{persona['Nombre']} tiene {persona['Edad']} años, vive en {persona['Direccion']} y su número de teléfono es {persona['Telefono']}")

if __name__ == "__main__":
    main()