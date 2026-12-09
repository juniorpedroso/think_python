'''
Exercício 7 – Comparando arquivos
Objetivo: praticar arquivos binários e funções hash.

Crie dois arquivos de texto:

moto1.txt
Royal Enfield Himalayan 450
Ano: 2026

moto2.txt
Royal Enfield Himalayan 450
Ano: 2026

Seu programa deverá:
1. Abrir os dois arquivos no modo binário (rb).
2. Ler seus conteúdos.
3. Comparar os conteúdos.
4. Informar se os arquivos são iguais.
5. Calcular o hash MD5 de cada arquivo.
6. Apresentar os resultados.
Depois, modifique uma informação em moto2.txt e execute novamente.

Desafio extra: crie duas funções:
- mesmo_conteudo()
- calcular_hash()
'''
import hashlib

arq_txt1 = 'moto1.txt'
arq_txt2 = 'moto2.txt'

# Função para calcular o Hash
def calcular_hash(arq):
    with open(arq, 'rb') as arquivo:
        conteudo = arquivo.read()
        resultado = hashlib.md5(conteudo)
        return resultado.hexdigest()

def mesmo_conteudo(arq1, arq2):
    # 1. Abrir os dois arquivos no modo binário (rb).
    # 2. Ler seus conteúdos.

    with open(arq1, 'rb') as arquivo1:
        conteudo1 = arquivo1.read()
    
    with open(arq2, 'rb') as arquivo2:
        conteudo2 = arquivo2.read()

    # 3. Comparar os conteúdos.
    return conteudo1 == conteudo2

# 4. Informar se os arquivos são iguais.
print(f'arq_txt1 == arq_txt2: {mesmo_conteudo(arq_txt1, arq_txt2)}')

print(f'Este é o hash MD5 do arq_txt1: {calcular_hash(arq_txt1)}')
print(f'Este é o hash MD5 do arq_txt2: {calcular_hash(arq_txt2)}')

with open(arq_txt2, 'a') as arq:
    arq.write('\nnova linha')

print(f'arq_txt1 == arq_txt2: {mesmo_conteudo(arq_txt1, arq_txt2)}')

print(f'Este é o hash MD5 do arq_txt1: {calcular_hash(arq_txt1)}')
print(f'Este é o hash MD5 do arq_txt2: {calcular_hash(arq_txt2)}')
