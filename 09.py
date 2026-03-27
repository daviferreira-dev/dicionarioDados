def calcular_media(notas):
    return sum(notas) / len(notas)
estudante = {
    'Daniel Jogadas': {
        'idade': 18,
        'cidade': 'Rio de Janeiro',
        'notas': [8.5, 9.0, 7.5],
        'media': calcular_media([8.5, 9.0, 7.5])
    },
    'Maria': {
        'idade': 20,
        'cidade': 'São Paulo',
        'notas': [6.5, 8.5, 7],
        'media': calcular_media([6.5, 8.5, 7])
    },
    'Tchomps': {
        'idade': 19,
        'cidade': 'Belo Horizonte',
        'notas': [4.0, 3.0, 5.5],
        'media': calcular_media([4.0, 3.0, 5.5])
    }
}

estudante['Tchomps']['notas'].append(9.5)

def adicionarAluno(nome, idade, cidade, notas):
    media = calcular_media(notas)
    estudante[nome] = {
        'idade': idade,
        'cidade': cidade,
        'notas': notas,
        'media': media
    }

def exibirEstudantes(estudante):
    for nome, info in estudante.items():
        print(f"Nome: {nome}")
        print(f"Idade: {info['idade']}")
        print(f"Cidade: {info['cidade']}")
        print(f"Notas: {', '.join(map(str, info['notas']))}")
        print(f"Média: {info['media']:.2f}")
        print("-"*30)

print("="*10, "Dados dos estudantes", "="*10)
print("="*50)
print("Para exibir os dados dos estudantes, basta digitar 1!")
print("Para adicionar um novo estudante, digite 2!")
print("Para finalizar o programa, digite 3!")
print("="*50)
opcao = input("Opção: ")
if opcao == '1':
    print("Exibindo os dados dos estudantes\n")
    exibirEstudantes(estudante)
elif opcao == '2':
    print("Adicionando um novo aluno\n")
    print("Digite as informações do aluno para cadastro.")
    nome = input("Digite o nome do aluno: ")
    idade = int(input("Digite a idade do aluno: "))
    cidade = input("Digite a cidade do aluno: ")
    notas = input("Digite as notas do aluno separadas por vírgula: ")
    notas = [float(nota.strip()) for nota in notas.split(',')]

    adicionarAluno(nome, idade, cidade, notas)
    print("Aluno adicionado com sucesso!\n")
    print("="*50)
    print("Exibindo os dados dos estudantes atualizados\n")
    exibirEstudantes(estudante)
elif opcao == '3':
    print("Programa finalizado pelo usuário.")