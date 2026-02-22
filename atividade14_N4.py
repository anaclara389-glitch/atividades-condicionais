while True:
    escolha = int(input("Você tem 3 opções: 1-somar, 2-subtrair, 3-sair:"))

    if escolha == 1:
        print("Você escolheu somar")
        n1 = float(input("Número 1: "))
        n2 = float(input("Número 2: "))
        print(n1 + n2)
        break
    elif escolha == 2:
        print("Você escolheu subtrair")
        n1 = float(input("Número 1: "))
        n2 = float(input("Número 2: "))
        print(n1 - n2)
        break
    elif escolha == 3:
        print("Você escolheu sair")
        break
    else:
        print("Resposta inválida")
        break
    