def main():

    salas = {
        "Aula-A": {"limite": 30, "ocupacion": 12},
        "Aula-B": {"limite": 20, "ocupacion": 20},
    }
    fin:bool = False

    while fin != True:
        reserva:str = input("entrada / salida / estado; sala;personas (fin para terminar): ").split(";")

        operacion = reserva[0]

if __name__ == "__main__":
    main()