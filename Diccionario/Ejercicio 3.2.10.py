def main():

    """
    ¿Qué representa el NIF y por qué debe ser la clave exterior?
    
    ¿Por qué los datos de un cliente forman otro diccionario en vez de una cadena larga con separadores?
    
    ¿Cómo consultarías un NIF inexistente sin encadenar un KeyError?
    
    """
    datos_cliente:dict = {}
    fin:bool = False

    while fin != True:
        decision:str = input("A(añadir), P(Mostrar listado), F(finalizar proceso): ")

        if decision == "F":
            return False
        
        elif decision == "A":
            nif:str = input(": ")
            if nif not in datos_cliente:

                    datos_cliente[nif] = {}

                    nombre:str = input("Nombre: ").title()
                    email:str = input("email: ")
                    preferente:str = input("preferente (S o N): ").upper()

                    datos_cliente[nif] = nombre, email, preferente

                    print(f"Cliente {nombre} añadido.") 

            else:
                verificacion:str = input("¿Quires sobre escribir este campo(s o n)?: ")
                if verificacion == "s":
                    datos_cliente[nif] = {}

                    nombre:str = input("Nombre: ").title()
                    email:str = input("email: ")
                    preferente:str = input("preferente (s o n): ").upper()

                    datos_cliente[nif] = nombre, email, preferente

                    print(f"Cliente {nombre} añadido.") 
                 
        elif decision == "P":
            print("Clientes preferentes:")
            for nif, (nombre, email, preferente) in datos_cliente.items():
                print(f"{nif} - {nombre}")

if __name__ == "__main__":
    main()
