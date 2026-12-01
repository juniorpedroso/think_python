'''
Exercício 8 – Desafio final: Sistema de gerenciamento de motocicletas
Desafio
Vamos criar um pequeno sistema utilizando os conhecimentos deste capítulo.

Você deverá desenvolver um programa que armazene informações de motocicletas utilizando tuplas.

Cada motocicleta deverá possuir:
- Modelo.
- Ano.
- Cilindrada.
- Preço.

Exemplo:
moto1 = ('Himalayan', 2026, 450, 35000)
moto2 = ('Interceptor', 2025, 650, 32000)
moto3 = ('Meteor', 2025, 350, 27000)

Crie uma tupla chamada motos que armazene as três motocicletas.
O programa deverá apresentar um menu:
1 - Listar todas as motocicletas
2 - Consultar uma motocicleta
3 - Mostrar a quantidade cadastrada
4 - Mostrar a motocicleta mais cara
5 - Mostrar o preço médio
0 - Sair

Requisitos:
1. Utilize uma tupla para armazenar as motocicletas.
2. Utilize for para percorrer os registros.
3. Utilize if para controlar as opções do menu.
4. Utilize funções para organizar o programa.
5. Utilize len() para contar as motocicletas.
6. Utilize max() ou uma lógica própria para encontrar a motocicleta mais cara.
7. Utilize sum() para calcular o preço médio.
Desafio adicional:

Crie uma função chamada consultar_moto(modelo) que receba o nome de uma motocicleta e retorne suas informações.
Se o modelo não existir, deverá retornar uma mensagem informando que a motocicleta não foi encontrada.
'''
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
    preco_maior = 0  # motos[0][3]
    for moto in motos:
        if preco_maior < moto[3]:
            preco_maior = moto[3]
            moto_cara = moto
    print('A motocicleta mais cara é:') 
    print_moto(moto_cara)

def preco_medio():
    print('\nPREÇO MÉDIO DAS MOTOCICLETAS')
    preco_total = 0
    for moto in motos:
        preco_total += moto[3]
    preco_medio = preco_total / len(motos)
    print(f'O preço médio das motocicletas é R$ {formatar_brasil(preco_medio,2)}')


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
