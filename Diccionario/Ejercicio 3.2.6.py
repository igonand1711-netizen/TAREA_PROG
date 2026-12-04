def main():

    """
    ¿Qué ocurre si se introduce dos veces el mismo campo: se debe actualizar, rechazar o preguntar de nuevo?

    ¿Qué diferencia hay entre asignar ficha[campo] = valor y usar setdefault()?

    ¿Qué valores deberían convertirse a número y cuáles deben conservarse como texto?
    
    """

    ficha:dict = {}

    campo = ""

    while campo != "fin":
        nombre:str = input("Nombre: ")

        ficha["nombre"] = nombre

        print(f"Despues de añadir nombre: {ficha}")

        edad:int = int(input("Edad: "))

        ficha["edad"] = edad

        print(f"Despues de añadir edad: {ficha}")

        ciudad:str = input("Ciudad: ")

        ficha["ciudad"] = ciudad

        print(f"Despues de añadir ciudad: {ficha}")

        campo = input("¿Quiere reescribir la ficha? (fin para terminar): ")

    print(f"Ficha final: {ficha}")

if __name__ == "__main__":
    main()