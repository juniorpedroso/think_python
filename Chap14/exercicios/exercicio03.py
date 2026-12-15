'''
Exercício 3 – Funções que retornam objetos
Objetivo: criar objetos dentro de funções.

Crie uma função chamada:
def criar_moto(modelo, ano, cilindrada):

Ela deverá:
1. Criar um objeto da classe Moto.
2. Atribuir os parâmetros aos atributos.
3. Retornar o objeto criado.
Depois, crie três motocicletas utilizando exclusivamente essa função.

Apresente os dados dos objetos criados.

'''
class Moto:
    ''' Classe Moto '''
    # Atributos da instância
    def __init__(self, modelo, ano, cilindrada):
        self.modelo = modelo
        self.ano = ano
        self.cilindrada = cilindrada

# Função para criar moto
def criar_moto(modelo, ano, cilindrada):
    moto = Moto(modelo, ano, cilindrada)
    return moto

# Função para apresentar moto
def apresentar_moto(moto):
    print(f'Modelo: {moto.modelo} Ano: {moto.ano} Cilindrada: {moto.cilindrada} cc')


# Criando os objeto através da função 
moto1 = criar_moto('Himalayan', 2026, 450)
moto2 = criar_moto('Super Meteor', 2025, 650)
moto3 = criar_moto('Interceptor', 2022, 650)

# apresentando os objetos
apresentar_moto(moto1)
apresentar_moto(moto2)
apresentar_moto(moto3)
