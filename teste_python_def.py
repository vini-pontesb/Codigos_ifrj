"""def exibirMensagem(nome):
    print(f'O nome informado é {nome}')
nome_inf = input('Informe um nome: ')
exibirMensagem(nome_inf)"""

def saudacao(nome):
    return f'O nome escrito foi {nome}. Seja bem vindo!'

nome_inf = input("Qual é o seu nome? ")
mensagem = saudacao(nome_inf)
print(mensagem)