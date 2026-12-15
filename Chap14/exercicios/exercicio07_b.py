
class Moto:
    """Classe Moto"""

    def __init__(self, modelo, ano, cilindrada, quilometragem, cor):

        # Atributos da instância
        self.modelo = modelo
        self.ano = ano
        self.cilindrada = cilindrada
        self.quilometragem = quilometragem
        self.cor = cor

    # Apresenta todos os dados da motocicleta
    def apresentar_moto(self):
        print(f'Modelo: {self.modelo}')
        print(f'Ano: {self.ano}')
        print(f'Cilindrada: {self.cilindrada} cc')
        print(f'Quilometragem: {self.quilometragem:,} km')
        print(f'Cor: {self.cor}')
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


# Criando os objetos
moto1 = Moto('Continental GT', 2020, 650, 15000, 'verde')
moto2 = Moto('Bear 650', 2026, 650, 5000, 'branca')
moto3 = Moto('Guerrilla 450', 2026, 450, 9000, 'amarela')

# Colocando as motos em uma lista
garagem = [moto1, moto2, moto3]

# Apresentando as motocicletas
for moto in garagem:
    moto.apresentar_moto()

# Atualizando quilometragem
print('\nTentando alterar a Km da moto1')
moto1.atualizar_km(10000)

print('\nTentando alterar a Km da moto2')
moto2.atualizar_km(7000)

moto2.apresentar_moto()

# Alterando a cor
print('\nAlterando a cor da moto3')
moto3.alterar_cor('Yellow Ribbon')
moto3.apresentar_moto()

# Calculando idade
print('\nCalculando idade da moto1')
idade_moto1 = moto1.calcular_idade(2026)

if idade_moto1 is not None:
    print(f'A idade da moto1 é {idade_moto1} anos.')
