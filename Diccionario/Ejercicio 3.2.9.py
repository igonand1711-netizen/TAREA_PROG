def main():

    """
    ¿Por qué el número de factura es una clave más adecuada que la posición de una lista?

    ¿Qué operación permite eliminar y recuperar el importe pagado en una sola acción?

    ¿Dónde guardarías el total cobrado para que no se confunda con las facturas que siguen pendientes?
    
    """

    fin: str = ""
    calculo: float = 0
    cobrado: float = 0
    facturas: dict = {}

    while fin != True:
        decision: str = input("A (Añadir importe) o P (Pagar importe): ").upper()
        if decision == "F":
                    fin = True
        factura: str = input("FXXX (ej. F001, F002...): ").upper()
        importe: float = float(input("Define el importe: "))
        if decision == "A":
            if factura not in facturas:
                calculo += importe
                facturas[factura] = importe
                print(f"Factura {factura} añadida.")

            else:
                print("Error: esa factura ya existe.")
                continue
        elif decision == "P":
            if factura in facturas:
                importe = facturas[factura]

                calculo -= importe
                cobrado += importe
                del facturas[factura]
                print(f"Factura {factura} pagada.")

            else:
                print("Error: esa factura no está pendiente.")
        else:
            print("Error: introduce A o P.")

        print(f"Pendiente: {calculo:.2f}€ | Cobrado: {cobrado:.2f}€")
        fin = input("F para terminar o ENTER para continuar: ").upper()

if __name__ == "__main__":
    main()
