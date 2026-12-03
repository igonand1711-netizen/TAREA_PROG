def main():

    """
    ¿La clave debe ser el nombre del artículo o un código? ¿Qué problema pueden causar los nombres escritos con mayúsculas distintas?
    
    Si se necesita guardar unidades y precio, ¿sería suficiente un número como valor o usarías un diccionario anidado?
    
    ¿Qué ventaja aporta values() para calcular el total?
    
    """

    fin = False
    cesta:dict = {}

    while fin != True:
        articulo:str = input("Articulo: ")
        precio:float = float(input("Precio: "))

        cesta[articulo] = precio

        decision:str = input("Quiere continuar? (fin para terminar): ")

        decision = decision.lower()

        if decision == "fin":
            fin = True
    
    print("Lista de la compra")

    for clave, valor in cesta.items():
        print(f"{clave}: {valor:.2f}€")

if __name__ == "__main__":
    main()