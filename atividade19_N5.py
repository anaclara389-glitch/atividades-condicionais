while True:
    try:
        n1 = int(input("Digite um número para criar a tabuada: "))
        for i in range(11):
            if n1 >= 0 and n1 <= 10:
                multi = i * n1 
                print(f"{i} x {n1} = {multi}")
            else:
                print("número inválido")
                break
        break
    except:
        print("Tente novamente")