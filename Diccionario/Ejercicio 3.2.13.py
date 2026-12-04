def main():

    taquillas:dict = {}
    fin:bool = False

    while fin != True:
        reserva:str = input("reservar / consultar / liberar;codigo;nombre (fin para terminar operacion): ").split(";")
        

        operacion = reserva[0]

        if operacion == "fin":
            fin = True

        else:

            codigo = reserva[1]

            if operacion == "reservar":

                nombre = reserva[2].title()
                
                if codigo in taquillas:
                    print(f"No se puede reservar {codigo}: esta ocupada por {taquillas.get(codigo)}")

                else:
                    taquillas[codigo] = nombre
                    print(f"Taquilla {codigo} reservada para {nombre}")

            elif operacion == "consultar":

                if codigo in taquillas:
                    print(f"{codigo} está ocupada por {nombre}")

                else:
                    
                    print(f"{codigo} está libre")

            elif operacion == "liberar":
                print(f"{codigo} esta libre")
                del taquillas[codigo]

if __name__ == "__main__":
    main()