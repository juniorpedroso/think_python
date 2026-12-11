'''
Exercício 8 – Desafio final: Gerenciador de motocicletas persistente
Projeto de conclusão do capítulo
Objetivo: reunir os conhecimentos dos capítulos anteriores com os conceitos de arquivos e bancos de dados.

Vamos criar um pequeno sistema de gerenciamento de motocicletas.

O programa deverá utilizar shelve para armazenar permanentemente os cadastros.
Menu principal
==================================
     GERENCIADOR DE MOTOCICLETAS
==================================

1 - Cadastrar motocicleta
2 - Listar motocicletas
3 - Consultar motocicleta
4 - Atualizar quilometragem
5 - Excluir motocicleta
6 - Sair

Escolha uma opção:
'''
import shelve

arquivo_db = 'garagem'
arquivo_txt = 'motocicletas.txt'

def menu():
    print("""
==================================
     GERENCIADOR DE MOTOCICLETAS
==================================

1 - Cadastrar motocicleta
2 - Listar motocicletas
3 - Consultar motocicleta
4 - Atualizar quilometragem
5 - Excluir motocicleta
6 - Gerar relatório (txt)
0 - Sair
""")
    try:
        opcao = int(input('Escolha uma opção: '))

        # verifica se foi digitado uma opcão válida entre 0 e 5
        if 0 <= opcao <= 6:
            return opcao
        
        print('Opção inválida')
        return -1
            
    except ValueError:
        print('Digite somente números')
        return -1

# Função auxiliar para validar entrada numérica
def input_numero(mensagem, minimo=0, maximo=None):
    """Função auxiliar para validar entrada numérica"""
    while True:
        try:
            valor = int(input(mensagem))

            if valor < minimo:
                print(f'❌ Valor deve ser maior ou igual a {minimo}!')
                continue

            if maximo is not None and valor > maximo:
                print(f'❌ Valor deve ser menor ou igual a {maximo}!')
                continue
            
            return valor
        
        except ValueError:
            print('❌ Digite um número válido!')


# Funçao para cadastrar motocicletas
def cadastro_moto():
    print('\n<< CADASTRO DE MOTOCICLETAS >>')

    # receba nas variáveis os dados das motocicletas
    while True:
        modelo = input('Digite o modelo: ').strip()

        # Certifica que o modelo não ficou vazio
        if modelo:
            break

        print('❌ O modelo não pode ficar vazio!')

    ano = input_numero('Digite o ano: ', 1930, 2040)
    cilindrada = input_numero('Digite a cilindrada: ', 50, 2000)
    cor = input('Digite a cor: ').strip()
    quilometragem = input_numero('Digite a quilometragem: ', 0, 200000)

    # cria um dicionário com os dados recebidos
    motocicleta = {
        'modelo': modelo,
        'ano': ano,
        'cilindrada': cilindrada,
        'cor': cor,
        'quilometragem': quilometragem,
    }

    # abre o banco de dados para salvar o cadastro
    with shelve.open(arquivo_db) as db:

        # Pega todas as chaves numéricas existentes e descobre o maior número
        codigos = [int(k) for k in db.keys() if k.isdigit()]
        proximo_cod = str(max(codigos, default=0) + 1)

        # cadastro no banco de dados
        db[proximo_cod] = motocicleta
        print(f'Motocicleta {modelo} cadastrada com código {proximo_cod}')

    print('Motocicleta cadastrada com sucesso!')


# Funçao para listar motocicletas
def listar_moto():
    print('\n--------------<< LISTA DE MOTOCICLETAS >>------------------')

    # Títulos

    with shelve.open(arquivo_db) as arq:
        if not arq:
            print('Banco de dados está vazio!')
            return

        print('COD   MODELO              ANO     CILINDRADA COR       KM')
        for cod, moto in arq.items():
            # print(str(cod).ljust(10), end='')
            # print(moto['modelo'].ljust(20))
            print(str(cod).ljust(6), end='')
            print(moto['modelo'].ljust(20), end='')
            print(str(moto['ano']).ljust(8), end='')
            print(str(moto['cilindrada']).ljust(11), end='')
            print(moto['cor'].ljust(10), end='')
            print(str(moto['quilometragem']).rjust(8))

# Funçao para consultar motocicletas
def consulta_moto():

    while True:
        moto_consulta = input('Digite o modelo ou código para consulta: ').strip()

        # não aceita espaço em branco
        if not moto_consulta:
            print('Digite um modelo ou código válido!')
            continue

        # verifica se foi digitado um número ou uma string
        if moto_consulta.isdigit():
            codigo = moto_consulta
            print(f'Consulta pelo código: {codigo}')

            with shelve.open(arquivo_db) as db:
                # se foi digitado um número a consulta é feita pelo código
                if codigo in db:
                    moto = db[codigo]
                    print(f"Modelo: {moto['modelo']}")
                    print(f"Ano: {moto['ano']}")
                    print(f"Cilindrada: {moto['cilindrada']} cc")
                    print(f"Cor: {moto['cor']}")
                    print(f"Quilometragem: {moto['quilometragem']} km")
                    return codigo, moto

                else:
                    print('Código não cadastrado!')


        else:
            modelo = moto_consulta
            print(f'Consulta pelo modelo: {modelo}')

            with shelve.open(arquivo_db) as db:
                for cod, moto in db.items():

                    if modelo.lower() == moto['modelo'].lower():
                        print(f'Cod: {cod}')
                        print(f"Modelo: {moto['modelo']}")
                        print(f"Ano: {moto['ano']}")
                        print(f"Cilindrada: {moto['cilindrada']} cc")
                        print(f"Cor: {moto['cor']}")
                        print(f"Quilometragem: {moto['quilometragem']} km")
                        return codigo, moto
                    
                print('Modelo não cadastrado!')

        break    


# Função para atualizar quilometragem
def atualiza_km():
    print('\n<< ATUALIZA QUILOMETRAGEM >>')

    cod, moto = consulta_moto()
    
    print(f"Modelo: {moto['modelo']}")
    print(f"Quilometragem atual: {moto['quilometragem']} km")

    nova_km = input_numero('Digite a nova quilometragem: ')

    km_atual = moto['quilometragem']

    if nova_km == km_atual:
        print('Você digitou a mesma quilometragem!')
        return

    if nova_km < km_atual:
        confirma = input(
            'A nova quilometragem é menor que a atual. '
            'Deseja confirmar? S/N: '
        ).strip().lower()

        if confirma != 's':
            print('Atualização cancelada!')
            return

    moto['quilometragem'] = nova_km

    with shelve.open(arquivo_db) as db:
        db[cod] = moto
        print('Quilometragem atualizada com sucesso!')


            

# Função para excluir motocicleta
def exclui_moto():
    print('\n<< ESCLUI MOTOCICLETA >>')

    cod, moto = consulta_moto()
    confirma = input(f'Confirma exclusão da moto {moto['modelo']}? S/N: ').strip().lower()
    if confirma == 's':
        with shelve.open(arquivo_db) as db:
            del db[cod]
            print('Motocicleta excluída.')


# Função para gerar relatório motocicletas.txt
def relatorio():
    print('\n<< GERANDO RELATÓRIO >>')
    with shelve.open(arquivo_db) as db:
    
            with open(arquivo_txt, 'w') as arquivo:
                arquivo.write('<< Relatório de motocicletas >>\n')
                arquivo.write('COD   MODELO              ANO     CILINDRADA COR       KM\n')
                for cod, moto in db.items():
                    arquivo.write(str(cod).ljust(6))
                    arquivo.write(moto['modelo'].ljust(20))
                    arquivo.write(str(moto['ano']).ljust(8))
                    arquivo.write(str(moto['cilindrada']).ljust(11))
                    arquivo.write(moto['cor'].ljust(10))
                    arquivo.write(str(moto['quilometragem']).rjust(8))
                    arquivo.write('\n')


# Loop principal
opcao = 1

while opcao != 0:
    opcao = menu()
    
    if opcao == 1:
        cadastro_moto()

    elif opcao == 2:
        listar_moto()
    
    elif opcao == 3:
        print('\n<< CONSULTA DE MOTOCICLETAS >>')
        consulta_moto()

    elif opcao == 4:
        atualiza_km()

    elif opcao == 5:
        exclui_moto()

    elif opcao == 6:
        relatorio()

    elif opcao == 0:
        print('\nSAINDO DO PROGRAMA......')
    
    else:
        print('\nDigite uma opcao válida')

