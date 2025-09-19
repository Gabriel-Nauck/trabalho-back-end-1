import random
import string

letras = string.ascii_letters
numeros = string.digits
simbolos = string.punctuation

caracteres_validos = letras + numeros + simbolos

tamanho_senha = 20
nome = "gabriel"
tamanho_nome = len(nome)

senha_base = ""
for i in range(tamanho_senha - tamanho_nome):
    senha_base = senha_base + random.choice(caracteres_validos)

ponto_de_insercao = len(senha_base) // 2

senha_final = senha_base[:ponto_de_insercao] + nome + senha_base[ponto_de_insercao:]

print(f"Sua senha segura é: {senha_final}")
