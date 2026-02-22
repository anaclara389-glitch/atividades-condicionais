while True:
    try:
        idade = int(input("Digite a sua idade: "))
        if idade >= 0 and idade < 16:
            print("Não pode votar")
            break
        elif idade >= 16 and idade <= 17:
            print("Votar é opcional")
            break
        elif idade >= 18 and idade <= 70:
            print("Votar é obrigatório")
            break
        elif idade > 70 and idade <= 120:
            print("Votar é opcional")
            break
        else:
            print("Digite uma idade válida")
    except:
        print("Tente novamente")
        