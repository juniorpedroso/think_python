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
3. Consultar por modelo
4. Consultar por código
5. Excluir motocicletas
6. Atualizar quilometragem motocicleta
0. Sair do programa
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
    while True:
        modelo = input('Digite o modelo: ').strip()

        # Certifica que o modelo não ficou vazio
        if modelo:
            break

        print('❌ O modelo não pode ficar vazio!')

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

        if not db:
            print('Nenhuma motocicleta cadastrada!')
            return

        for chave, valor in db.items():
            print(f'{chave}: {valor}')
            
    print('-' * 35)


# Função de consultar por modelo
def consulta_modelo():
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

# Função de consultar por modelo
def consulta_codigo():
    print('\nCONSULTAR MOTOCICLETA')

    codigo = input('Digite o código da motocicleta: ').strip()

    with shelve.open(r'dados_motos\garagem') as db:

        if codigo in db:
            moto = db[codigo]

            print(f"Modelo: {moto['modelo']}")
            print(f"Ano: {moto['ano']}")
            print(f"Cilindrada: {moto['cilindrada']} cc")
            print(f"Quilometragem: {moto['quilometragem']} km")

        else:
            print('Motocicleta não encontrada!')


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

    codigo = input('Digite o código da motocicleta: ').strip()

    with shelve.open(r'dados_motos\garagem') as db:

        if codigo not in db:
            print('Motocicleta não encontrada!')
            return

        moto = db[codigo]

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

        db[codigo] = moto

        print('Quilometragem atualizada com sucesso!')

opcao = 1

while opcao != 0:
    opcao = menu()
    
    if opcao == 1:
        cadastro_moto()

    elif opcao == 2:
        listar_moto()
    
    elif opcao == 3:
        consulta_modelo()

    elif opcao == 4:
        consulta_codigo()

    elif opcao == 5:
        exclui_moto()

    elif opcao == 6:
        atualiza_km()

    elif opcao == 0:
        print('\nSAINDO DO PROGRAMA......')
    
    else:
        print('\nDigite uma opcao válida')

