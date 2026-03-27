dicionario = {
    "gato" : "chat",
    "dog": "chien",
    "cavalo":"cheval" 
}
# adicionar uma chave e um valor novo
dicionario['ave'] = 'galin'
print(dicionario)
print("="*50)
# deletar chave e valor dela consequentemente 
del dicionario['dog']
print(dicionario)
print("="*50)
dicionario['cachorro'] = 'ayelPit'
print(dicionario)
print("="*50)
dicionario.popitem()
print(dicionario)
print("="*50)
dicionario['russoChines'] = 'Peidin Maev Nikov'
print(dicionario)