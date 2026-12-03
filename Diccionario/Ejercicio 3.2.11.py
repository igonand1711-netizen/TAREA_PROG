def main():

    datos_cliente:dict = {}
    fin:bool = False

    datos:str = input("Introduce la informacion con este orden(nif(0);nombre(1);email(2);teléfono(3);descuento(4)): ").split(";")

    datos_cliente[datos[0]] = {}
    datos_cliente[datos[0]] = datos[1]
    print(datos_cliente)
    
if __name__ == "__main__":
    main()