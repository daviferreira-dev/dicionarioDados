cadastro = {}

while True:
    nome = input("Digite um nome para cadastro (ou ENTER para sair): ")
    if nome == '':
        print("Entrada finalizada pelo usuário.")
        break

    idade_texto = input("Digite a idade: ")
    if idade_texto == '':
        print("Idade não pode ficar em branco. Tente novamente.")
        continue

    try:
        idade = int(idade_texto)
    except ValueError:
        print("Idade inválida. Informe um número inteiro.")
        continue

    cidade = input("Digite a cidade: ")
    if cidade == '':
        print("Cidade não pode ficar em branco. Tente novamente.")
        continue

    cadastro[nome] = {'idade': idade, 'cidade': cidade}
    print("Cadastro realizado com sucesso!\n")

if not cadastro:
    print("Nenhum cadastro realizado.")
else:
    print("="*50)
    print("="*25, "Dados Cadastrados com sucesso!", "="*25)
    for nome, dados in cadastro.items():
        print(f"Nome: {nome}")
        print(f"Idade: {dados['idade']}")
        print(f"Cidade: {dados['cidade']}")
        print("-"*30)