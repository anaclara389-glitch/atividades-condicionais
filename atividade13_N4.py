
while True:
    try:
        n1 = float(input("Digite a 1° nota: "))
        if n1 <= 10 and n1 >= 0:
            print("Nota válida")
            break
        else:
            print("Nota inválida")
    except:
        print("Tente novamente")

while True:
    try:
        n2 = float(input("Digite a 2° nota: "))
        if n2 <= 10 and n2 >= 0:
            print("Nota válida")
            break
        else:
            print("Nota inválida")
    except:
        print("Tente novamente")

while True:
    try:
        n3 = float(input("Digite a 3° nota: "))
        if n3 <= 10 and n3 >= 0:
            print("Nota válida")
            break
        else:
            print("Nota inválida")
    except:
        print("Tente novamente")
media = (n1 + n2+ n3) / 3
print(f"Sua média foi: {media}")