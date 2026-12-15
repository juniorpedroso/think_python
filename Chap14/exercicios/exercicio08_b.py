
from datetime import datetime
from decimal import Decimal, InvalidOperation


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
# CLASSE MOTO
# ==================================================

class Moto:

    def __init__(self, codigo, modelo, ano, cilindrada,
                 quilometragem, cor, preco):

        self.codigo = codigo
        self.modelo = modelo
        self.ano = ano
        self.cilindrada = cilindrada
        self.quilometragem = quilometragem
        self.cor = cor
        self.preco = preco

    # Apresenta os dados da motocicleta
    def apresentar_moto(self):

        print('\n' + '=' * 40)
        print(f'Código: {self.codigo}')
        print(f'Modelo: {self.modelo}')
        print(f'Ano: {self.ano}')
        print(f'Cilindrada: {self.cilindrada} cc')
        print(f'Quilometragem: {self.quilometragem:,} km')
        print(f'Cor: {self.cor}')
        print(f'Preço: R$ {self.preco:,.2f}')

        idade = self.calcular_idade()

        if idade is not None:
            print(f'Idade da moto: {idade} anos')

        print('=' * 40)

    # Atualiza a quilometragem
    def atualizar_km(self, nova_km):

        if nova_km < 0:
            print('Erro: quilometragem negativa!')
            return False

        if nova_km < self.quilometragem:
            print('Nova quilometragem menor que a atual!')
            return False

        if nova_km == self.quilometragem:
            print('Quilometragem igual à atual!')
            return False

        self.quilometragem = nova_km

        print('Quilometragem atualizada com sucesso!')
        return True

    # Altera a cor
    def alterar_cor(self, nova_cor):

        if not nova_cor.strip():
            print('A cor não pode ficar vazia!')
            return False

        self.cor = nova_cor.strip()

        print('Cor alterada com sucesso!')
        return True

    # Calcula a idade da motocicleta
    def calcular_idade(self):

        ano_atual = datetime.now().year

        if self.ano > ano_atual:
            return None

        return ano_atual - self.ano


# ==================================================
# CLASSE GARAGEM
# ==================================================

class Garagem:

    def __init__(self):
        self.motocicletas = []

    # Cadastra uma motocicleta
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

        # Armazena o objeto na lista
        self.motocicletas.append(motocicleta)

        print(f'\nMotocicleta cadastrada com sucesso!')
        print(f'Código gerado: {codigo}')

    # Lista todas as motocicletas
    def listar_motos(self):

        print('\n========== LISTA DE MOTOS ==========')

        if not self.motocicletas:
            print('Nenhuma motocicleta cadastrada.')
            return

        for motocicleta in self.motocicletas:
            motocicleta.apresentar_moto()

    # Consulta motocicleta pelo código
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

                motocicleta.apresentar_moto()

                return motocicleta

        print('Motocicleta não encontrada!')
        return None

    # Remove uma motocicleta
    def remover_moto(self):

        print('\n========== REMOVER MOTO ==========')

        if not self.motocicletas:
            print('Nenhuma motocicleta cadastrada.')
            return

        codigo_consulta = input_numero(
            'Digite o código da motocicleta: ', 1
        )

        for motocicleta in self.motocicletas:

            if codigo_consulta == motocicleta.codigo:

                motocicleta.apresentar_moto()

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

    # Mostra a quantidade de motocicletas
    def quantidade_motos(self):

        qtd = len(self.motocicletas)

        print('\n========== QUANTIDADE DE MOTOS ==========')
        print(f'Existem {qtd} motocicletas cadastradas.')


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


def alteracao_cor(garagem):

    print('\n========== ALTERAR COR ==========')

    moto_alterar = garagem.consultar_moto()

    if moto_alterar is None:
        return

    print(f'Modelo: {moto_alterar.modelo}')
    print(f'Cor atual: {moto_alterar.cor}')

    nova_cor = input_texto('Digite a nova cor: ')

    moto_alterar.alterar_cor(nova_cor)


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
5 - Alterar cor
6 - Remover motocicleta
7 - Quantidade de motocicletas
0 - Sair

====================================
""")

    return input_numero('Escolha uma opção: ', 0, 7)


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
            alteracao_cor(garagem)

        elif opcao == 6:
            garagem.remover_moto()

        elif opcao == 7:
            garagem.quantidade_motos()

        elif opcao == 0:
            print('\nSAINDO DO PROGRAMA...')
            break


# ==================================================
# EXECUÇÃO DO PROGRAMA
# ==================================================

if __name__ == '__main__':
    main()
