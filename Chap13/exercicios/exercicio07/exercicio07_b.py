import hashlib

arq_txt1 = 'moto1.txt'
arq_txt2 = 'moto2.txt'


# Função para calcular o Hash MD5
def calcular_hash(arq):
    with open(arq, 'rb') as arquivo:
        conteudo = arquivo.read()
        return hashlib.md5(conteudo).hexdigest()


# Função para comparar os arquivos
def mesmo_conteudo(arq1, arq2):
    with open(arq1, 'rb') as arquivo1:
        conteudo1 = arquivo1.read()

    with open(arq2, 'rb') as arquivo2:
        conteudo2 = arquivo2.read()

    return conteudo1 == conteudo2


# Função para apresentar os resultados
def apresentar_resultados(arq1, arq2):

    iguais = mesmo_conteudo(arq1, arq2)

    print('\n' + '-' * 45)
    print(f'Os arquivos são iguais? {iguais}')

    print(f'\nHash MD5 de {arq1}:')
    print(calcular_hash(arq1))

    print(f'\nHash MD5 de {arq2}:')
    print(calcular_hash(arq2))

    print('-' * 45)


# Primeira comparação
print('COMPARAÇÃO INICIAL')
apresentar_resultados(arq_txt1, arq_txt2)


# Alterando o segundo arquivo
with open(arq_txt2, 'a') as arq:
    arq.write('\nnova linha')


# Segunda comparação
print('\nCOMPARAÇÃO APÓS ALTERAÇÃO')
apresentar_resultados(arq_txt1, arq_txt2)