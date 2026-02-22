#cadastro
while True:
    try:
        nome = input("Digite seu nome: ")
        
        if len(nome) < 3:
            print("Nome inválido")
            print("Digite novamente")
        else:
            print("Nome cadastrado")
            print(f"Olá {nome}, podemos prosseguir para a próxima etapa")
            break
    except:
        print("Tente novamente")
print("----------") 
while True:
    try:
        idade = int(input("Digite a sua idade: "))
        
        if idade >= 16 and idade <= 120:
            print("Idade cadastrada")
            print("Podemos prosseguir para a próxima etapa")
            break
        else:
            print("Sua idade não é válida")
            print("Digite novamente")
    except:
        print("Tente novamente")
print("----------")       
while True:
    try:
        salario = float(input("digite o seu salário: "))
        
        if salario > 0:
            print("Salário cadastrado")
            print("O cadastro foi concluído com sucesso!")
            break
        else:
            print("Salário inválido")
            print("Digite um número de salário válido")
    except:
        print("Tente novamente")
print("----------")