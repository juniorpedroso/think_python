import string

pontuacao = string.punctuation

def limpar_palavra(palavra):
    return palavra.strip(pontuacao).lower()


texto = "HIMALAYAN, Interceptor! METEOR."

palavras = texto.split()

for palavra in palavras:
    print(limpar_palavra(palavra))

print(pontuacao)
