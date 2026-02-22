while True:
    try:
        numero = int(input("Digite um número inteiro positivo: "))
        if numero < 0:
            print("Digite apenas números positivos")
        else:
            print(numero)

    except:
        print("Digite novamente")