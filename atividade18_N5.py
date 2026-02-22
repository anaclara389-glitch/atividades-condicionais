while True:
    try:
        preco = float(input("Coloque o preço do produto: "))
        if preco > 0:
            print("Valor válido")
        else:
            print("Valor inválido")
        if preco > 100:
            print("aplicando desconto de 15%")
            desconto = preco * 0.85
            print(f"O seu produto com o desconto de 15% ficou em R${desconto}")
        else:
            print(f"O preço do produto ficou em R${preco}")
            break
    except:
        print("Tente novamente")