def main():

    """
    ¿Por qué items() expresa mejor la intención que recorrer índices?
    
    ¿Qué colección elegirías si una asignatura pudiera aparecer varias veces con créditos diferentes?
    
    ¿Qué debería mostrar el programa si el diccionario estuviera vacío?
    
    """

    diccionario:dict = {"Matematicas": 6, "Fisica": 4, "Quimica": 5}

    for clave, valor in diccionario.items():
        print(f"{clave} tiene {valor} creditos")

    calculo:int = 0

    for i in diccionario.values():
        calculo += i 

    print(f"Total de creditos: {calculo}")
if __name__ == "__main__":
    main()