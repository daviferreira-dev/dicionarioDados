agenda = {}
while True:
    print("="*50, "\nCadastro de Contatos\n", "="*50)
    nome = input("Digite um nome para cadastro: ")
    if nome == '':
        print("Insira o nome para prossegurir com o cadastro")
        break
    telefone = input("Digite o telefone: ")
    agenda[nome] = telefone
    print("Cadastro realizado com sucesso!\n")

while True:
    pesquisa = input("Digite um nome para a busca: ")
    if pesquisa == '':
        print("Busca finalizada pelo usuário.")
        break
    if pesquisa in agenda:
        print(f"Telefone de {pesquisa}: {agenda[pesquisa]}")
    else:
        print(f"Nome {pesquisa} não encontrado na agenda.")
        print("Digite um nome válido para a busca.")