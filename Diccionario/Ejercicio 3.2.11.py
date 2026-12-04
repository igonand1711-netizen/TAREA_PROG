def main():

    datos_cliente:dict = {}
    fin:bool = False

    datos:str = input("Introduce la informacion con este orden(nif(0);nombre(1);email(2);teléfono(3);descuento(4): ").split(";")

    datos[4] = float(datos[4])

    datos_cliente[datos[0]] = {"nombre": datos[1], "email": datos[2], "telefono": datos[3], "descuento": datos[4]}
    print(datos_cliente)
    
    
if __name__ == "__main__":
    main()