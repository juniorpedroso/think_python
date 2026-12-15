'''
Exercício 7 – Classe com __init__() e métodos
Objetivo: praticar a estrutura apresentada no Python Crash Course.

Agora vamos utilizar a maneira mais organizada de criar classes.

Crie uma classe chamada Moto contendo:

Atributos:
- Modelo.
- Ano.
- Cilindrada.
- Quilometragem.
- Cor.

Métodos:
apresentar_moto()
Apresenta todos os dados da motocicleta.

atualizar_km(nova_km)
Atualiza a quilometragem, desde que o novo valor não seja inferior ao atual.

alterar_cor(nova_cor)
Permite modificar a cor da motocicleta.

calcular_idade(ano_atual)
Retorna a idade da motocicleta, considerando o ano de fabricação.

Crie três objetos e teste todos os métodos.
'''
class Moto:
    """ Classe Moto """
    def __init__(self, modelo, ano, cilindrada, quilometragem, cor):

        # Atributos da Instância
        self.modelo = modelo
        self.ano = ano
        self.cilindrada = cilindrada
        self.quilometragem = quilometragem
        self.cor = cor

        # Métodos da instância
        
    # Método para apresentar todos os dados da motocicleta
    def apresentar_moto(self):
        print(f'Modelo: {self.modelo}')
        print(f'Ano: {self.ano}')
        print(f'cilindrada: {self.cilindrada} cc')
        print(f'quilometragem: {self.quilometragem} km')
        print(f'Cor: {self.cor}')
        print('-' * 35)

    # Método que atualiza a quilometragem, desde que o novo valor não seja inferior ao atual.
    def atualizar_km(self, nova_km):
        if nova_km < 0:
            print('Erro: quilometragem não pode ser negativa.')

        elif nova_km < self.quilometragem:
            print('Nova quilometragem é menor que a atual.')

        elif nova_km == self.quilometragem:
            print('Nova quilometragem é igual a atual.')

        else:
            self.quilometragem = nova_km
            print('Km atualizada com sucesso')

    # Método que Permite modificar a cor da motocicleta.
    def alterar_cor(self, nova_cor):
        self.cor = nova_cor

    # Método que Retorna a idade da motocicleta, considerando o ano de fabricação.
    def calcular_idade(self, ano_atual):
        idade = ano_atual - self.ano
        return idade
        
# Criando 3 objetos Moto
moto1 = Moto('Continental GT', 2020, 650, 15000, 'verde')
moto2 = Moto('Bear 650', 2026, 650, 5000, 'branca')
moto3 = Moto('Guerrilla 450', 2026, 450, 9000, 'amarela')

# colocando as motos em uma lista
garagem = [moto1, moto2, moto3]
for moto in garagem:
    # apresentando as motos
    moto.apresentar_moto()

print('Tentando alterar a Km da moto1')
moto1.atualizar_km(10000)
print('Tentando alterar a Km da moto2')
moto2.atualizar_km(7000)
moto2.apresentar_moto()

print('Alterar a cor da moto3')
moto3.alterar_cor('yellow Ribbon')
moto3.apresentar_moto()

print('Calcular idade da moto1')
idade_moto1 = moto1.calcular_idade(2026)
print(f'A idade da moto1 é {idade_moto1} anos')
