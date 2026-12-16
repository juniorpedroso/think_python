'''
Exercício 8 – Desafio final: Gerenciador de motocicletas com métodos
Projeto de conclusão
Objetivo: reunir os conhecimentos dos capítulos 14 e 15.

Vamos criar um pequeno sistema de gerenciamento de motocicletas.

Crie uma classe chamada Moto contendo os seguintes atributos:
- Código.
- Modelo.
- Ano.
- Cilindrada.
- Quilometragem.
- Preço.

Implemente os seguintes métodos:

Método	            Finalidade
__init__()	        Inicializar os atributos
__str__()	        Apresentar os dados da moto
atualizar_km()	    Atualizar a quilometragem
calcular_consumo()	Calcular consumo médio
tem_mais_km()	    Comparar quilometragens
validar_moto()	    Validar os dados

Crie também uma classe chamada Garagem.

Ela deverá possuir:
- Uma lista para armazenar as motocicletas.
- Um método cadastrar_moto().
- Um método listar_motos().
- Um método consultar_moto().
- Um método excluir_moto().
- Um método calcular_valor_total().

Crie um menu utilizando while e if/elif/else:
====================================
       GERENCIADOR DE MOTOS
====================================

1 - Cadastrar motocicleta
2 - Listar motocicletas
3 - Consultar motocicleta
4 - Atualizar quilometragem
5 - Excluir motocicleta
6 - Calcular valor total da garagem
0 - Sair
Escolha uma opção:

Desafio extra:
1. Utilize __str__() para apresentar as motocicletas.
2. Utilize assert para verificar condições importantes.
3. Utilize métodos para controlar as operações da garagem.
4. Impeça o cadastro de duas motocicletas com o mesmo código.
5. Impeça a atualização da quilometragem para um valor inferior ao atual.
'''
from decimal import Decimal, InvalidOperation
from datetime import datetime

# ==================================================
# CLASSE MOTO
# ==================================================

class Moto:
    """ Classe Moto """
    # Atributos da instância
    def __init__(self, codigo, modelo, ano, cilindrada, quilometragem, cor, preco):
        self.codigo = codigo
        self.modelo = modelo
        self.ano = ano
        self.cilindrada = cilindrada
        self.quilometragem = quilometragem
        self.cor = cor
        self.preco = preco

    # Métodos da instância
    def __str__(self):
        return (f'Código: {self.codigo}\n'
                f'Modelo: {self.modelo}\n'
                f'Ano: {self.ano}\n'
                f'Cilindrada: {self.cilindrada} cc\n'
                f'Quilometragem: {self.quilometragem} km\n'
                f'Cor: {self.cor}\n'
                f'Preço: R$ {self.preco:.2f}\n'
                )


    def atualizar_km(self, nova_km):

        if nova_km < 0:
            print('Nova quilometragem não pode ser menor que 0')
            return False

        if nova_km < self.quilometragem:
            print('Nova quilometragem não pode ser menor que a atual')
            return False

        if nova_km == self.quilometragem:
            print('Nova quilometragem é igual a quilometragem atual')
            return False

        self.quilometragem = nova_km
        print('Quilometragem atualizada com sucesso')
        return True


    def calcular_consumo(self, distancia, litros_consumidos):

        if distancia <= 0:
            raise ValueError('A distância deve ser maior que zero.')

        if litros_consumidos <= 0:
            raise ValueError('Os litros devem ser maiores que zero.')

        self.consumo_medio = distancia / litros_consumidos

        return self.consumo_medio
    


    def tem_mais_km(self, outra_moto):
        return self.quilometragem > outra_moto.quilometragem

   
   
    def validar_moto(self):

        assert self.codigo > 0, 'Código inválido'

        assert self.modelo.strip(), 'Modelo não pode ficar vazio'

        assert 1930 <= self.ano <= datetime.now().year, 'Ano inválido'

        assert self.cilindrada > 0, 'Cilindrada inválida'

        assert self.quilometragem >= 0, 'Quilometragem inválida'

        assert self.cor.strip(), 'Cor não pode ficar vazia'

        assert self.preco >= 0, 'Preço inválido'

        return True


# ==================================================
# CLASSE GARAGEM
# ==================================================

class Garagem:
    """ Classe Garagem """
    
    # Atributo da instância
    def __init__(self):
        self.motocicletas = []

    # Métodos da instância
    def cadastrar_moto(self):
        print('\n========== CADASTRO DE MOTOS ==========')
        
        # Gera automaticamente um código único
        if not self.motocicletas:
            codigo = 1
        else:
            codigo = max(
                moto.codigo for moto in self.motocicletas
            ) + 1

        modelo = input_texto('Digite o modelo: ')

        ano_atual = datetime.now().year

        ano = input_numero(
            'Digite o ano: ', 1930, ano_atual
        )

        cilindrada = input_numero(
            'Digite a cilindrada: ', 1
        )

        quilometragem = input_numero(
            'Digite a quilometragem: ', 0
        )

        cor = input_texto('Digite a cor: ')

        preco = input_preco('Digite o preço: R$ ')

        # Cria o objeto Moto
        motocicleta = Moto(
            codigo,
            modelo,
            ano,
            cilindrada,
            quilometragem,
            cor,
            preco
        )

        # Valida os dados da motocicleta
        try:
            motocicleta.validar_moto()

        except AssertionError as erro:
            print(f'Erro ao cadastrar motocicleta: {erro}')
            return

        # Armazena o objeto na lista
        self.motocicletas.append(motocicleta)

        print(f'\nMotocicleta cadastrada com sucesso!')
        print(f'Código gerado: {codigo}')


    # Método para listar motos
    def listar_motos(self):

        print('\n========== LISTA DE MOTOS ==========')

        if not self.motocicletas:
            print('Nenhuma motocicleta cadastrada.')
            return

        for motocicleta in self.motocicletas:
            print(motocicleta)


    # Método para Consultar motocicleta pelo código
    def consultar_moto(self):

        print('\n========== CONSULTA DE MOTOS ==========')

        if not self.motocicletas:
            print('Nenhuma motocicleta cadastrada.')
            return None

        codigo_consulta = input_numero(
            'Digite o código da motocicleta: ', 1
        )

        for motocicleta in self.motocicletas:

            if codigo_consulta == motocicleta.codigo:

                print(motocicleta)

                return motocicleta

        print('Motocicleta não encontrada!')
        return None


    # Método para Excluir uma motocicleta
    def excluir_moto(self):

        print('\n========== REMOVER MOTO ==========')

        if not self.motocicletas:
            print('Nenhuma motocicleta cadastrada.')
            return

        codigo_consulta = input_numero(
            'Digite o código da motocicleta: ', 1
        )

        for motocicleta in self.motocicletas:

            if codigo_consulta == motocicleta.codigo:

                print(motocicleta)

                confirma = input(
                    'Deseja remover esta motocicleta? S/N: '
                ).strip().lower()

                if confirma == 's':

                    self.motocicletas.remove(motocicleta)

                    print('Motocicleta removida com sucesso!')

                elif confirma == 'n':
                    print('Remoção cancelada.')

                else:
                    print('Opção inválida. Remoção cancelada.')

                return

        print('Motocicleta não encontrada!')


    # Método para calcular o valor total das motocicletas
    def calcular_valor_total(self):

        qtd_estoque = len(self.motocicletas)

        total_garagem = sum(
            moto.preco for moto in self.motocicletas
        )

        print('=' * 35)
        print('Situação do Estoque:')
        print(f'Estoque Atual: {qtd_estoque}')
        print(f'Valor total do estoque: R$ {total_garagem:.2f}')
        print('=' * 35)        

# ==================================================
# FUNÇÕES AUXILIARES
# ==================================================

def input_numero(mensagem, minimo=0, maximo=None):
    """Recebe e valida números inteiros."""

    while True:
        try:
            valor = int(input(mensagem))

            if valor < minimo:
                print(f'Valor deve ser maior ou igual a {minimo}!')
                continue

            if maximo is not None and valor > maximo:
                print(f'Valor deve ser menor ou igual a {maximo}!')
                continue

            return valor

        except ValueError:
            print('Digite um número inteiro válido!')


def input_preco(mensagem):
    """Recebe e valida valores monetários."""

    while True:
        try:
            entrada = input(mensagem).strip().replace(',', '.')
            valor = Decimal(entrada)

            if not valor.is_finite() or valor < 0:
                print('Digite um preço válido e não negativo!')
                continue

            return valor

        except InvalidOperation:
            print('Digite um preço válido!')


def input_texto(mensagem):
    """Impede o recebimento de textos vazios."""

    while True:
        valor = input(mensagem).strip()

        if valor:
            return valor

        print('Este campo não pode ficar vazio!')


# ==================================================
# FUNÇÕES DE ATUALIZAÇÃO
# ==================================================

def atualizar_quilometragem(garagem):

    print('\n========== ATUALIZAR QUILOMETRAGEM ==========')

    moto_atualizar = garagem.consultar_moto()

    if moto_atualizar is None:
        return

    print(f'Modelo: {moto_atualizar.modelo}')
    print(f'Quilometragem atual: {moto_atualizar.quilometragem} km')

    nova_km = input_numero(
        'Digite a nova quilometragem: ', 0
    )

    moto_atualizar.atualizar_km(nova_km)



# ==================================================
# MENU PRINCIPAL
# ==================================================

def menu():

    print("""
====================================
       GERENCIADOR DE MOTOS
====================================

1 - Cadastrar motocicleta
2 - Listar motocicletas
3 - Consultar motocicleta
4 - Atualizar quilometragem
5 - Excluir motocicleta
6 - Calcular valor total da garagem
0 - Sair

====================================
""")

    return input_numero('Escolha uma opção: ', 0, 6)


# ==================================================
# FUNÇÃO PRINCIPAL
# ==================================================

def main():

    garagem = Garagem()

    while True:

        opcao = menu()

        if opcao == 1:
            garagem.cadastrar_moto()

        elif opcao == 2:
            garagem.listar_motos()

        elif opcao == 3:
            garagem.consultar_moto()

        elif opcao == 4:
            atualizar_quilometragem(garagem)

        elif opcao == 5:
            garagem.excluir_moto()

        elif opcao == 6:
            garagem.calcular_valor_total()


        elif opcao == 0:
            print('\nSAINDO DO PROGRAMA...')
            break


# ==================================================
# EXECUÇÃO DO PROGRAMA
# ==================================================

if __name__ == '__main__':
    main()
