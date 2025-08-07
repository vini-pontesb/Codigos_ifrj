while True:
    try:
        n1 = int(input("Digite um número inteiro (dividendo): "))
        n2 = int(input("Digite outro número inteiro (divisor): "))
        div = n1/n2
        print(f"O resultado da divisão é: {div}")
        break
    except ValueError:
        print("O valor informado não é um número")