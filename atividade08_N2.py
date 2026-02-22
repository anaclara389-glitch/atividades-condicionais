senha = int(input("Digite uma senha de 4 dígitos entra 1000 e 9999: "))
while True:
    if senha >= 1000 and senha <= 9999:
        print(senha)
        break
    else:
        print("Siga as instruções citadas acima")
        break
