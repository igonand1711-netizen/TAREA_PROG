def main():

    menu = {
        "Bowl mediterráneo": {
            "ingredientes": ["arroz", "tomate", "aceite"],
            "precio": 8.50,
        },
        "Bocadillo vegetal": {
            "ingredientes": ["pan", "gluten", "lechuga", "tomate"],
            "precio": 6.00,
        },
        "Tortilla": {
            "ingredientes": ["huevo", "patata", "cebolla"],
            "precio": 5.00,
        },
        "Galleta": {
            "ingredientes": ["harina", "gluten", "cacao"],
            "precio": 2.50,
        }
    }

    alergia:str = input(": ").lower()

    print(f"platos sin {alergia}: ")
    for plato, ingredientes in menu.items():
        if alergia not in ingredientes["ingredientes"]:
            print(f"{plato}, {ingredientes["precio"]:.2f}€")


if __name__ == "__main__":
    main()