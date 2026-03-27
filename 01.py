dicionario = {"gato": "chat", "dog": "chien", "cavalo":"cheval"}
palavras = {"gato", "leão", "cavalo"}

for palavra in palavras: 
    if palavra in dicionario:
        print(f"{palavra} -> {dicionario[palavra]}")
    else:
        print(f"{palavra} não está no dicionário")