moto1 = ('Himalayan', 2026, 450, 35000)
moto2 = ('Interceptor', 2025, 650, 32000)
moto3 = ('Meteor', 2025, 350, 27000)

motos = (moto1, moto2, moto3)

titulo = ('Modelo',
          'Ano',
          'Cilindrada',
          'Preço'
          )

def menu():
    print('''
\n1 - Listar todas as motocicletas
2 - Consultar uma motocicleta
3 - Mostrar a quantidade cadastrada
4 - Mostrar a motocicleta mais cara
5 - Mostrar o preço médio
0 - Sair
''')
    
    try:
        opcao = int(input('Digite uma opção: '))

        # verifica se foi digitado uma opcão válida entre 0 e 5
        if 0 <= opcao <= 5:
            return opcao
        
        print('Opção inválida')
        return -1
            
    except ValueError:
        print('Digite somente números')
        return -1

def print_moto(motocicleta):
    # Função para imprimir as características da motocicleta
    for nome, valor in zip(titulo, motocicleta):
        
        if nome == 'Preço':
            valor = f'R$ {formatar_brasil(valor, 2)}'        

        print(f'{nome}: {valor}')

def formatar_brasil(valor, decimais=0):
    """Formata um número no padrão brasileiro (1.234,56)"""
    texto = f'{valor:,.{decimais}f}'
    return texto.replace(',', 'X').replace('.', ',').replace('X', '.')


def listar_motos():
    print('\nLISTAGEM DE MOTOCICLETAS')
    for moto in motos:
        print('-' * 30)
        print_moto(moto)

def consulta_moto():
    print('\nCONSULTA DE MOTOCICLETA')
    moto_a_consultar = input('Digite um modelo: ').strip().lower()

    for moto in motos:
        if moto_a_consultar == moto[0].lower():
            print('Moto cadastrada.')
            print_moto(moto)
            return
        
    print(f'A motocicleta {moto_a_consultar} não está cadastrada!')

def quantidade_motos():
    print('\nQUANTIDADE DE MOTOCICLETAS')
    print(f'Existem {len(motos)} motocicletas cadastradas.')


def mais_cara():
    print('\nMOTOCICLETA MAIS CARA')

    moto_cara = max(motos, key=lambda moto: moto[3])

    print('A motocicleta mais cara é:')
    print_moto(moto_cara)

def preco_medio():
    print('\nPREÇO MÉDIO DAS MOTOCICLETAS')

    # Aqui aparece outro recurso interessante: generator expression.
    preco_total = sum(moto[3] for moto in motos)
    media = preco_total / len(motos)

    print(f'O preço médio é R$ {formatar_brasil(media, 2)}')


def main():
    """ Função principal do programa """
    while True:
        opcao = menu()

        # opcao para listar as motocicletas
        if opcao == 1:
            listar_motos()

        # opcao para consultar motocicleta
        elif opcao == 2:
            consulta_moto()

        # opção que mostra a quantidade motocicletas cadastradas
        elif opcao == 3:
            quantidade_motos()

        # opção para mostrar a motocicleta mais cara
        elif opcao == 4:
            mais_cara()

        # opção para mostrar o preço médio das motocicletas
        elif opcao == 5:
            preco_medio()
        
        # opção para sair do programa
        elif opcao == 0:
            print('Saindo do programa......')
            break
        
        else:
            print('Tente novamente!')


if __name__ == '__main__':
    main()
