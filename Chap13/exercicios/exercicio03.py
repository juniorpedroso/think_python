'''
Exercício 3 – Lendo e acrescentando informações
Objetivo: praticar os modos r e a.

Utilize o arquivo criado no exercício anterior.

Seu programa deverá:
1. Abrir o arquivo e apresentar todas as informações cadastradas.
2. Perguntar ao usuário se deseja acrescentar uma observação.
3. Caso a resposta seja positiva, solicitar a observação.
4. Acrescentar a informação ao final do arquivo.
5. Apresentar novamente o conteúdo atualizado.

Exemplo:
Observação: motocicleta utilizada para viagens.

Desafio extra: permita acrescentar várias observações sem apagar as anteriores.
'''
nome_arquivo = 'minha_moto.txt'

# leitura e apresentacao do arquivo
def apresentar_arquivo(nome_arquivo):
    with open(nome_arquivo, 'r', encoding='utf-8') as arq:
        conteudo = arq.read()
    print(conteudo)

# acrescentar informacao
def acrescentar_informacao(nome_arquivo, informacao):
    with open(nome_arquivo, 'a', encoding='utf-8') as arq:
        arq.write(f'{informacao}\n')
    print('Informação gravada!')

opcao = 's'

# loop para aguardar a opcao do usuário
while opcao == 's':
    apresentar_arquivo(nome_arquivo)
    opcao = input('Deseja acrescentar alguma informação? S/N: ').strip().lower()
    if opcao == 's':
        informacao = input('Digite a informação: ')
        acrescentar_informacao(nome_arquivo, informacao)

    elif opcao == 'n':
        print('Saindo do programa....')

    else:
        print('Digite S ou N')
        opcao = 's'
