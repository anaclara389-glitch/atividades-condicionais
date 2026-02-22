while True:
    try:
        salario = float(input("Digite o seu salário: "))
        if salario >= 1320 and salario <= 50000:
            print(f"Seu salário é: {salario}")
            break
        else: 
            print("valor inválido")
            break
    except:
        print("Digite um número")
        