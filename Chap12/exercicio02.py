'''
Exercício 2 – Palavras únicas
Utilize o texto abaixo:

Seu programa deverá:
1. Converter todas as palavras para minúsculas.
2. Remover a pontuação.
3. Identificar as palavras únicas.
4. Mostrar quantas palavras únicas existem.

Resultado esperado: um total de palavras diferentes, sem contar as repetições.
'''

texto = """
A Himalayan é uma motocicleta.
A Himalayan é confortável.
A Royal Enfield fabrica motocicletas.
"""
import string

pontuacao = string.punctuation
palavras_unicas = {}

def limpa_palavra(palavra):
    return palavra.lower().strip(pontuacao)

palavras = texto.split()

for palavra in palavras:
    palavra_limpa = limpa_palavra(palavra)

    # Evita armazenar palavras vazias
    if palavra_limpa:
        palavras_unicas[palavra_limpa] = 1

print('Palavras únicas:')
for palavra in palavras_unicas:
    print(palavra)

print(f'Existem {len(palavras_unicas)} palavras diferentes.')
