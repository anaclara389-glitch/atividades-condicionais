pecas = int(input("Quantidade de peças: "))

if pecas >= 0 and pecas <= 1000:
    print(f"Você possui: {pecas} peças")
else:
    print("Número de peças inválido")