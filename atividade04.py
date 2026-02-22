while True:
    try:
        nota = float(input("Digite sua nota: "))
        if nota >= 0 and nota <= 10:
            print(f"Sua nota é: {nota}")
        else:
            print("Digite uma nota válida")
    except:
        print("Digite novamente")
