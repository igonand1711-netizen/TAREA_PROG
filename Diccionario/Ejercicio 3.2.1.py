def main():

    """
    ¿Por qué la divisa es una buena clave y el símbolo un buen valor?

    ¿Usarías divisas["Libra"] o divisas.get("Libra") en este programa?¿Qué comportamiento necesita cada caso?
    No, 

    ¿Qué harías si quisieras aceptar euro y Euro como la misma clave?
    Utilizar .capitalize() y en caso de que haya escpacios .strip()    
"""

    divisa:dict = {"Euro": "€", "Dollar": "$", "Yen": "¥", "Libra": "£"}

    tipo_moneda: str= input("Inserte una divisa (Euro, Dollar, Yen): ")

    resultado:str = tipo_moneda.strip().capitalize()

    if resultado not in divisa:
        print("hola")


    if resultado in divisa:
        if resultado == "Euro":
            print(f"Simbolo de Euro: {divisa['Euro']}")
        elif resultado == "Dollar":
            print(f"Simbolo de Dollar: {divisa['Dollar']}")
        elif resultado == "Yen":
            print(f"Simbolo de Yen: {divisa['Yen']}")
        elif resultado == "Libra":
            print(f"divisa no disponible: {resultado}")

if __name__ == "__main__":
    main()