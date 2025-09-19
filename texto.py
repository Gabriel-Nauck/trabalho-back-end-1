texto = input("Digite um texto: ")

# separar as palavras sem usar split
palavras = []
palavra = ""
for letra in texto:
    if letra == " ":
        if palavra != "":
            palavras.append(palavra)
            palavra = ""
    else:
        palavra += letra
if palavra != "":
    palavras.append(palavra)

print("Quantidade de palavras:", len(palavras))

# palavra mais longa sem max
mais_longa = palavras[0]
for p in palavras:
    if len(p) > len(mais_longa):
        mais_longa = p
print("Mais longa:", mais_longa)

# palavra mais comum sem max
contagem = {}
for p in palavras:
    if p in contagem:
        contagem[p] += 1
    else:
        contagem[p] = 1

mais_comum = palavras[0]
for p in contagem:
    if contagem[p] > contagem[mais_comum]:
        mais_comum = p
print("Mais comum:", mais_comum)
