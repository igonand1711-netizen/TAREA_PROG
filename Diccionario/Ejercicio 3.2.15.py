def main():

    salas = {
        "Aula-A": {"limite": 30, "ocupacion": 12},
        "Aula-B": {"limite": 20, "ocupacion": 20},
    }
    fin: bool = False

    while fin != True:
        entrada: list = input().strip().split(";")
        operacion: str = entrada[0]

        if operacion == "fin":
            fin = True

        elif operacion in ("entrada", "salida", "estado"):
            # entrada/salida necesitan 3 campos; estado necesita 2
            campos_necesarios: int = 2 if operacion == "estado" else 3
            if len(entrada) != campos_necesarios:
                print("Formato incorrecto.")
                continue

            sala: str = entrada[1]

            if sala not in salas:
                print(f"{sala}: sala desconocida.")
                continue

            limite: int = salas[sala]["limite"]
            ocupacion: int = salas[sala]["ocupacion"]
            libres: int = limite - ocupacion

            if operacion == "estado":
                print(f"{sala}: {ocupacion}/{limite} personas ({libres} plazas libres).")
                continue

            # entrada o salida: validar la cantidad
            try:
                personas: int = int(entrada[2])
            except ValueError:
                print(f"{sala}: cantidad no válida.")
                continue

            if personas <= 0:
                print(f"{sala}: la cantidad debe ser positiva.")
                continue

            if operacion == "entrada":
                if ocupacion + personas > limite:
                    print(f"{sala}: no hay aforo suficiente ({libres} plazas libres).")
                else:
                    salas[sala]["ocupacion"] += personas
                    print(f"{sala}: entrada registrada.")

            else:  # salida
                if ocupacion - personas < 0:
                    print(f"{sala}: la salida deja una ocupación negativa.")
                else:
                    salas[sala]["ocupacion"] -= personas
                    print(f"{sala}: salida registrada.")

        else:
            print("Operación desconocida.")


if __name__ == "__main__":
    main()