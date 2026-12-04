def main():
    """
    ¿Qué representa la clave 404 y por qué el valor necesita otro diccionario?
    
    ¿Usarías estados[404] o estados.get(404) si el código procede del teclado?
    
    ¿Cómo evitarías que consultar un código desconocido lo añadiera al catálogo?
    
    """

    estados = {
        200: {"texto": "Correcto", "nivel": "ok"},
        404: {"texto": "No encontrado", "nivel": "aviso"},
        500: {"texto": "Error interno", "nivel": "critico"},
}
    
    entrada:str = int(input(": "))

    if entrada not in estados:
        print("Error")
        return False
    
    else:
        codigo = estados[entrada]
        print(f"{entrada} | {codigo["texto"]} | nivel: {codigo["nivel"]}")
if __name__ == "__main__":
    main()