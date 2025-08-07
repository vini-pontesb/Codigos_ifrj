while True:
    try:
        n1 = int(input("Digite um número inteiro par (dividendo): "))
        while n1 % 2 != 0:
            n1 = int(input(f"{n1} não é um número par, digite novamente: ")) 
        print(f"O número digitado é: {n1}")
        break
    except ValueError: 
        print("O valor informado não é um número")
