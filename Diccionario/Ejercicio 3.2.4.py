def main():

    """
    ¿Por qué conviene que la clave sea el número 2 y no el texto "02"?

    ¿Qué parte del problema resuelve el diccionario y qué parte requiere validar la entrada?
    
    ¿Qué salida producirías para 31/13/2028 sin ocultar el error?

    """

    meses:dict = {  1: "enero",
                    2: "febrero",
                    3: "marzo",
                    4: "abril",
                    5: "mayo", 
                    6: "junio", 
                    7: "julio", 
                    8: "agosta", 
                    9: "septiembre", 
                    10: "octubre", 
                    11: "noviembre", 
                    12: "diciembre"
    }

    fecha:str = input("Fecha (dd/mm/aaaa): ").split("/")

    fecha[1] = int(fecha[1])
    
    mes = meses.get(fecha[1])

    print(f"{fecha[0]} de {mes} de {fecha[2]}")
if __name__ == "__main__":
    main()