while True:
    try:
        idade = int(input("Digite sua idade: "))
        if idade >= 0 and idade <= 120:
            print(f"Sua idade é: {idade}")
            break
        else:
            print("Digite uma idade válida")
    except:
        print("Digite novamente")
