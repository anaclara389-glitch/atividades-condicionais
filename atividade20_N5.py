#Cadastro de alunos
while True:
    try:
        nome = input("Nome: ")
        if len(nome) < 3:
            print("Digite um nome válido")
        else:
            print(f"Bem-vindo {nome}, seu nome foi cadastrado")
            break
    except:
        print("Tente novamente")
print("----------")      
while True:
    try:
        idade = int(input("Idade: "))
        if idade >= 5 and idade <= 18:
            print("Sua idade foi cadastrada")
            break
        else:
            print("Digite uma idade válida para estudante")
    except:
        print("Tente novamente")
print("----------")
while True:
    try:
        nota1 = float(input("Digite a 1ª nota: ")) 
        
        if nota1 >= 0 and nota1 <= 10:
            print("Nota válida")
            break
        else:
            print('Nota inválida')
    except:
        print("Tente novamente")
print("----------")
while True:
    try:
        nota2 = float(input("Digite a 2ª nota: "))  
        
        if nota2 >= 0 and nota2 <= 10:
            print("Nota válida")
            break
        else:
            print("Nota inválida")
    except:
        print("Tente novamente")
print("----------")
media = (nota1 + nota2) / 2
print(f"Suas notas foram:{nota1} e {nota2}, a media ficou em {media}")

if media >= 0 and media <= 6:
    print("Infelizmente você ficou de recuperação")
elif media >= 7 and media <= 8:
    print("Parabéns, você ficou na média")
else:
    print("Parabéns, você passou de ano com uma ótima nota!")
 