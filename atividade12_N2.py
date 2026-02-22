cont = 0

for i in range(3):
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    if senha == "1234" and usuario == "admin":
        print("Acesso permitido")
        break
    else:
        ("Acesso negado")
        cont = cont + 1
    
    if cont == 3:
        print("Muitas tentativas")
    