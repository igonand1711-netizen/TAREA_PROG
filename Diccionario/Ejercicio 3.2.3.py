def main():
    """
    ¿Qué representa la clave del diccionario y por qué no necesitas buscar la manzana recorriendo una lista?

    ¿Qué diferencia habría entre consultar con get() y comprobar antes con in?

    ¿Dónde validarías la cantidad para evitar que un error de entrada modifique el cálculo?
    
    """

    precio:dict = {"platano": 1.35, "manzana": 0.80, "pera": 0.85, "naranja": 0.70}

    fruta:str = input("")
    kg:float = float(input(""))

    fruta = fruta.strip().lower()

    eleccion = precio.get(fruta)

    if fruta not in precio:
        print("La ´fruta´ que intenta insertar no se encuentra en nuestro catalogo")
        return False

    if kg >= 0:
        print("Debe insertar una cantidad de por encima de 0")
        return False

    if fruta in precio:
        if fruta == "platano":
            calculo:float = kg * eleccion
        elif fruta == "manzana":
            calculo:float = kg * eleccion
        elif fruta == "pera":
            calculo:float = kg * eleccion
        elif fruta == "naranja":
            calculo:float = kg * eleccion

    print(f"{kg} kg de {fruta}: {calculo:.2f}€")

if __name__ == "__main__":
    main()