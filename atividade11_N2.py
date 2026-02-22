while True:
    try:
        operacao = input("Digite a operação desejada (+, -, *, /): ")
        n1 = float(input("Digite um número: "))
        n2 = float(input("Digite outro número: "))

        if operacao == "+":
            print(n1 + n2)
            break
        elif operacao == "-":
            print(n1 - n2)
            break
        elif operacao == "*":
            print(n1 * n2)
            break
        else:
            print(n1 / n2)
            break
    except:
        print("escreva apenas números")
