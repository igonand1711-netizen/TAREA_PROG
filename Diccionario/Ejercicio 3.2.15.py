def main():

    salas = {
        "Aula-A": {"limite": 30, "ocupacion": 12},
        "Aula-B": {"limite": 20, "ocupacion": 20},
    }
    fin:bool = False

    while fin != True:
        entrada:str = input("entrada / salida / estado; sala;personas (fin para terminar): ").split(";")

        operacion = entrada[0]
        sala = entrada[1]
        limite = salas[sala]["limite"]
        ocupacion = salas[sala]["ocupacion"]

        if operacion == "entrada":
            personas = entrada[3]
            personas = int(personas)

            if sala not in salas:
                print("Aula no existente")
            
            else:
                libres:int = limite - ocupacion

                if ocupacion + personas > limite:
                    print("No hay espacio suficiente")


if __name__ == "__main__":
    main()