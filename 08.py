votos = {}

while True:
    print("="*50, "\nSistema de Votação\n", "="*50)
    print("Digite o nome do candidato para votar ou ENTER para finalizar a votação.")
    print("BOA VOTAÇÃO!\n")
    candidato = input("Digite o nome do candidato: ")
    if candidato == '':
        print("Escolha um candidato para prosseguir com a votação.")
        break
    if candidato in votos: 
        votos[candidato] += 1
    else:        
        votos[candidato] = 1
    print("Voto registrado com sucesso!\n")
print("="*50, "\nResultados da Votação\n", "="*50)
for candidato, quantidade in votos.items():
    print(f"Candidato: {candidato} - Votos: {quantidade}")
    print("-"*30)
    print("O candidato mais votado é:", max(votos, key=votos.get))