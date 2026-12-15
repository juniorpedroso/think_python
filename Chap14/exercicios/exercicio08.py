'''
Exercício 8 – Desafio final: Gerenciador de motocicletas com classes
Desafio de conclusão
Objetivo: reunir os conhecimentos dos capítulos anteriores com classes, métodos e funções.

Vamos criar um pequeno sistema de gerenciamento de motocicletas.
1. Crie uma classe Moto
Ela deverá possuir:
- Código.
- Modelo.
- Ano.
- Cilindrada.
- Quilometragem.
- Cor.
- Preço.
Utilize __init__() para inicializar os atributos.
2. Crie os seguintes métodos
Método	Função
apresentar()	Apresentar os dados da moto
atualizar_km()	Atualizar quilometragem
alterar_cor()	Modificar a cor
calcular_idade()	Calcular idade da moto

3. Crie uma classe Garagem
Ela deverá armazenar uma lista de motocicletas.

Crie os métodos:
- cadastrar_moto()
- listar_motos()
- consultar_moto()
- remover_moto()
- quantidade_motos()

4. Desenvolva um menu
O menu deverá apresentar:
====================================
       GERENCIADOR DE MOTOS
====================================

1 - Cadastrar motocicleta
2 - Listar motocicletas
3 - Consultar motocicleta
4 - Atualizar quilometragem
5 - Alterar cor
6 - Remover motocicleta
7 - Quantidade de motocicletas
0 - Sair

====================================
Escolha uma opção:


Utilize while, if, elif, else e tratamento de entradas inválidas.

Regras adicionais:
- Não permitir códigos duplicados.
- Não permitir quilometragem negativa.
- Não permitir remover uma motocicleta inexistente.
- A consulta deverá aceitar o código da motocicleta.
- Utilize métodos das classes para executar as operações.
Não precisa utilizar shelve neste exercício. Vamos nos concentrar nas classes e nos objetos.
'''

class Moto:

    def __init__(self, codigo, modelo, ano, cilindrada, quilometragem, cor, preco):
        # Atributos da instância
        self.codigo = codigo
        self.modelo = modelo
        self.ano = ano
        self.cilindrada = cilindrada
        self.quilometragem = quilometragem
        self.cor = cor
        self.preco = preco

    # Apresenta todos os dados da motocicleta
    def apresentar_moto(self):
        print(f'Código: {self.codigo}')
        print(f'Modelo: {self.modelo}')
        print(f'Ano: {self.ano}')
        print(f'Cilindrada: {self.cilindrada} cc')
        print(f'Quilometragem: {self.quilometragem:,} km')
        print(f'Cor: {self.cor}')
        print(f'Preco: {self.preco}')
        print(f'Idade da moto: {self.calcular_idade(ano_atual)} anos')
        print('-' * 35)

    # Atualiza a quilometragem
    def atualizar_km(self, nova_km):

        if nova_km < 0:
            print('Erro: quilometragem negativa.')

        elif nova_km < self.quilometragem:
            print('Nova quilometragem é menor que a atual.')

        elif nova_km == self.quilometragem:
            print('Quilometragem igual à atual.')

        else:
            self.quilometragem = nova_km
            print('Quilometragem atualizada com sucesso!')

    # Altera a cor
    def alterar_cor(self, nova_cor):
        self.cor = nova_cor
        print(f'Cor alterada para {self.cor}.')

    # Calcula a idade
    def calcular_idade(self, ano_atual):

        if ano_atual < self.ano:
            print('Erro: ano atual anterior ao ano de fabricação.')
            return None

        return ano_atual - self.ano

class Garagem:

    # Atributos da instância
    def __init__(self):
        self.motocicletas = []

    
    # Método para cadastro de motocicleta
    def cadastrar_moto(self):
        print('CADASTRO DE MOTOS')

        # Verifica se a lista de motocicletas está vazia, se sim, atribui 1 ao código
        if not self.motocicletas:
            codigo = 1
        # Se a lista de motocicletas não está vazia, soma mais 1 ao tamanho da lista
        else:
            # Se você só quer saber qual é o número do maior código (sem se importar com a moto em si), 
            # combine o max() com uma list comprehension:
            codigo = max(motocicleta.codigo for motocicleta in self.motocicletas) + 1
        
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
        cor = input('Digite a cor: ').strip()
        preco = input_numero('Digite o preço: ')

        motocicleta = Moto(codigo, modelo, ano, cilindrada, quilometragem, cor, preco)

        self.motocicletas.append(motocicleta)
        print('Motocicleta cadastrada com sucesso.')


    # Método para listar motocicletas
    def listar_motos(self):
        print('LISTA DE MOTOS')
        for motocicleta in self.motocicletas:
            motocicleta.apresentar_moto()
            
    
    # Método para consultar motocicletas por código
    def consultar_moto(self):
        print('CONSULTA DE MOTOS')
        codigo_consulta = input('Digite o código da motocicleta: ').strip()
        for motocicleta in self.motocicletas:
            if int(codigo_consulta) == motocicleta.codigo:
                motocicleta.apresentar_moto()
                
                return motocicleta
        
        print('Motocicleta não encontrada!')


    # Método para remover motocicleta
    def remover_moto(self):
        print('REMOVER MOTO')
        codigo_consulta = input('Digite o código da motocicleta para remover: ').strip()
        for motocicleta in self.motocicletas:
            if int(codigo_consulta) == motocicleta.codigo:
                
                motocicleta.apresentar_moto()

                confirma = input('DESEJA REMOVER ESTA MOTOCICLETA? S/N: ').strip().lower()
                if confirma == 's':
                    self.motocicletas.remove(motocicleta)                    
                    print('Motocicleta removida!')

                return
                       
        print('Motocicleta não encontrada!')


    # Método para mostrar a quantidade de motocicletas
    def quantidade_motos(self):
        print('QUANTIDADE DE MOTOS')
        qtd = len(self.motocicletas)
        print(f'Existem {qtd} motocicletas cadastradas.\n')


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


from datetime import datetime

ano_atual = datetime.now().year

# Menu do programa
def menu():
    print("""
====================================
       GERENCIADOR DE MOTOS
====================================

1 - Cadastrar motocicleta
2 - Listar motocicletas
3 - Consultar motocicleta
4 - Atualizar quilometragem
5 - Alterar cor
6 - Remover motocicleta
7 - Quantidade de motocicletas
0 - Sair

====================================
""")
    try:
        return int(input('Escolha uma opção: ').strip())
    except ValueError:
        print('Digite somente números!')
        return -1



def atualizar_quilometragem():
    print('ATUALIZAR QUILOMETRAGEM')

    # Recebe a moto a atualizar depois de uma consulta em garagem
    moto_atualizar = garagem.consultar_moto()

    # Mostra os dados atuais antes da alteração
    print(f'Modelo: {moto_atualizar.modelo}')
    print(f'Quilometragem atual {moto_atualizar.quilometragem} km')
    
    # recebe a nova quilometragem
    nova_km = input_numero('Digite a nova quilometragem: ', 0)
    
    # atualiza o objeto
    moto_atualizar.atualizar_km(nova_km)


def alteracao_cor():
    print('ALTERAR COR')

    # Recebe a moto a alterar 
    moto_alt_cor = garagem.consultar_moto()

    # Mostra os dados atuais antes da alteração
    print(f'Modelo: {moto_alt_cor.modelo}')
    print(f'Cor atual {moto_alt_cor.cor}')
    
    # recebe a nova quilometragem
    nova_cor = input('Digite a nova cor: ').strip()
    
    # atualiza o objeto
    moto_alt_cor.alterar_cor(nova_cor)



# Criando um objeto Garagem
garagem = Garagem()

opcao = 1

while opcao != 0:

    opcao = menu()
    if opcao == 1:
        garagem.cadastrar_moto()

    elif opcao == 2:
        garagem.listar_motos()

    elif opcao == 3:
        garagem.consultar_moto()

    elif opcao == 4:
        atualizar_quilometragem()

    elif opcao == 5:
        alteracao_cor()

    elif opcao == 6:
        garagem.remover_moto()

    elif opcao == 7:
        garagem.quantidade_motos()

    elif opcao == 0:
        print('\nSAINDO DO PROGRAMA......')
        
    else:
        print('\nDigite uma opcao válida')        
