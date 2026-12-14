# 1. Questionário de Interesse 
while True:
    nome = input("Qual é o seu nome? ")
    if nome.replace (" ", "").isalpha():
        break
    else:
        print("Nome inválido, por favor utilize somente letras")
while True:
    idade = input(f"Olá {nome}, qual é a sua idade atual?")
    if idade.isdigit() and 0 < int(idade) < 123:
        break
    else:
        print ("Idade inválida, por favor utilize somente números inteiros")
while True:
    aniversario = input(f"{nome}, você já fez aniversário esse ano? S/N ") 
    if aniversario.lower() == "s":
        print("Sim")
        nascimento_idade = (2026 -int(idade)) 
        break
    elif aniversario.lower() == "n":
        print("Não")
        nascimento_idade = (2026 -int(idade) - 1)
        break
    else:
        print("Por favor, responda S/N para a pergunta.")

print(f"Olá {nome}, você tem {idade} anos e nasceu em {nascimento_idade}")