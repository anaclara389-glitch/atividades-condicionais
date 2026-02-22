while True:
    try:
        valor = float(input("Informe o valor de saque: "))#para pegar o erro de digitação, o input
        if valor >= 10 and valor <= 1000:                 #deve estar detro do "try", e não fora.
            print("Valor aceito")
            break
        else:
            print("informações erradas")
    except:
         print("tente novamente")

if valor % 10 == 0:
    print("Saque aprovado")
else:
    print("Saque negado")


