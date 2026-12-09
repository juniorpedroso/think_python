'''
Exercício 5 – Criando um banco de dados com Shelve
Objetivo: praticar armazenamento persistente.

Crie um banco de dados chamado garagem.

Cadastre três motocicletas utilizando o shelve.

Cada motocicleta deverá conter:
- Modelo.
- Ano.
- Cilindrada.
- Quilometragem.
Utilize um dicionário para armazenar as características de cada motocicleta.

Seu programa deverá:
1. Cadastrar as três motocicletas.
2. Listar todas as motocicletas.
3. Consultar uma motocicleta pela chave.
4. Atualizar a quilometragem de uma motocicleta.
5. Fechar o banco de dados.
Desafio extra: encerre o programa e execute novamente. Verifique se as informações continuam armazenadas.
'''
import shelve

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


# menu principal
def menu():
    print('''
\n<< CADASTRO DE MOTOCICLETAS >>
1. Cadastrar motocicletas
2. Listar motocicletas
3. Consultar motocicletas
4. Excluir motocicletas
5. Atualizar quilometragem motocicleta
6. Sair do programa
''')
    try:
        return int(input('Escolha uma opção: ').strip())
    except ValueError:
        print('Digite somente números!')
        return -1


# Função de cadastro de motocicletas
def cadastro_moto():
    print('\nCADADASTRO DE MOTOCICLETAS')

    # Recebe nas variáveis os dados da motocicleta
    modelo = input('Digite o modelo: ').strip().lower()
    ano = input_numero('Digite o ano: ', 1930, 2030)
    cilindrada = input_numero('Digite a cilindrada: ', 300, 750)
    quilometragem = input_numero('Digite a quilometragem: ', 0) 

    # Cria um dicionários com os dados recebidos
    motocicleta  = {
        'modelo': modelo,
        'ano': ano,
        'cilindrada': cilindrada,
        'quilometragem': quilometragem
    }

    # Abre o banco de dados
    with shelve.open(r'dados_motos\garagem') as db:

        # Pega todas as chaves numéricas existentes e descobre o maior número
        codigos = [int(k) for k in db.keys() if k.isdigit()]
        proximo_cod = str(max(codigos, default=0) + 1)

        # Cadastro da moto no Banco de dados
        db[proximo_cod] = motocicleta
        print(f"Moto {modelo} cadastrada com código {proximo_cod}!")

    print('Motocicleta cadastrada com sucesso!')


# Função de listar motocicletas
def listar_moto():
    print('\nLISTA DE MOTOCICLETAS')

    with shelve.open(r'dados_motos\garagem') as db:
        for chave, valor in db.items():
            print(f'{chave}: {valor}')
            
    print('-' * 35)


# Função de consultar motocicletas
def consulta_moto():
    print('\nCONSULTAR MOTOCICLETAS')

    moto_consulta = input('Digite a moto para consultar: ').strip().lower()
    with shelve.open(r'dados_motos\garagem') as db:
        for moto in db.values():
            if moto_consulta == moto['modelo'].lower():
                print('MOTOCICLETA CADASTRADA')
                print(f"Modelo: {moto['modelo']}")
                print(f"Ano: {moto['ano']}")
                print(f"Cilindrada: {moto['cilindrada']} cc")
                print(f"Quilometragem: {moto['quilometragem']} km")
                return
        print(f'A motocicleta {moto_consulta} não está cadastrada!')


# Função de excluir motocicleta
def exclui_moto():
    print('\nEXCLUIR MOTOCICLETA')
    
    moto_consulta = input('Digite a moto para excluir: ').strip().lower()
    with shelve.open(r'dados_motos\garagem') as db:
        for codigo, moto in db.items():
            if moto_consulta == moto['modelo'].lower():
                print(f"Modelo: {moto['modelo']}")
                print(f"Ano: {moto['ano']}")
                print(f"Cilindrada: {moto['cilindrada']} cc")
                print(f"Quilometragem: {moto['quilometragem']} km")
                
                excluir = input('DESEJA ESCLUIR ESTA MOTOCICLETA? S/N: ').strip().lower()
                if excluir == 's':
                    del db[codigo]
                    print('Moto excluída!')

                return
        print(f'A motocicleta {moto_consulta} não está cadastrada!')


# Função de atualizar quilometragem
def atualiza_km():
    print('\nATUALIZAR QUILOMETRAGEM')

    moto_consulta = input('Digite a moto para atualizar quilometragem: ').strip().lower()
    with shelve.open(r'dados_motos\garagem') as db:
        for codigo, moto in db.items():
            if moto_consulta == moto['modelo'].lower():
                print(f"Modelo: {moto['modelo']}")
                print(f"Ano: {moto['ano']}")
                print(f"Cilindrada: {moto['cilindrada']} cc")
                print(f"Quilometragem: {moto['quilometragem']} km")
                
                nova_quilometragem = input_numero('Digite a nova quilometragem: ')

                if nova_quilometragem < int(moto['quilometragem']):
                    altera = input('Quilometragem digitada é menor que a cadastrada, confirma alteração? S/N: ').strip().lower()
                    if altera == 's':
                        moto['quilometragem'] = nova_quilometragem
                        
                        # confirma a gravação no Banco de Dados
                        db[codigo] = moto
                        print('Quilometragem atualizada com sucesso!')
                        return
                    
                    if altera == 'n':
                        return

                elif nova_quilometragem == int(moto['quilometragem']):
                    print('Você digitou a mesma quilometragem')
                    return

                elif nova_quilometragem > int(moto['quilometragem']):
                    moto['quilometragem'] = nova_quilometragem
                    
                    # confirma a gravação no Banco de Dados
                    db[codigo] = moto
                    print('Quilometragem atualizada com sucesso!')
                    return
                    
                
        print(f'A motocicleta {moto_consulta} não está cadastrada!')



opcao = 1

while opcao != 6:
    opcao = menu()
    
    if opcao == 1:
        cadastro_moto()

    elif opcao == 2:
        listar_moto()
    
    elif opcao == 3:
        consulta_moto()

    elif opcao == 4:
        exclui_moto()

    elif opcao == 5:
        atualiza_km()

    elif opcao == 6:
        print('\nSAINDO DO PROGRAMA......')
    
    else:
        print('\nDigite uma opcao válida')

