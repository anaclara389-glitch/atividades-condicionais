while True:
    try:
        numero = int(input("Digite um número: "))
        if numero % 2 == 0 and numero > 0:
            print(f'{numero} é par')
            break
        elif numero < 0:
            print("Número inválido")
        else:
            print(f'{numero} é ímpar')
            break
    except:
        print("Digite um número")

