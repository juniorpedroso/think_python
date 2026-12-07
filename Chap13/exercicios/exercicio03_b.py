
nome_arquivo = 'minha_moto.txt'

# leitura e apresentação do arquivo
def apresentar_arquivo(nome_arquivo):
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arq:
            conteudo = arq.read()

        print(conteudo)

    except FileNotFoundError:
        print('Arquivo ainda não existe.')


# acrescentar informação
def acrescentar_informacao(nome_arquivo, informacao):
    with open(nome_arquivo, 'a', encoding='utf-8') as arq:
        arq.write(f'{informacao}\n')

    print('Informação gravada!')


opcao = 's'

# loop para aguardar a opção do usuário
while opcao == 's':

    apresentar_arquivo(nome_arquivo)

    opcao = input(
        'Deseja acrescentar alguma informação? S/N: '
    ).strip().lower()

    if opcao == 's':

        informacao = input('Digite a informação: ').strip()

        if informacao:
            acrescentar_informacao(nome_arquivo, informacao)
        else:
            print('A informação não pode ficar vazia!')

    elif opcao == 'n':
        print('Saindo do programa...')

    else:
        print('Digite S ou N')
        opcao = 's'
