'''
Exercício 5 – Funções puras e impuras
Objetivo: identificar funções que modificam objetos.

Crie duas funções:
Função A
def atualizar_km(moto, nova_km):

Deverá modificar diretamente a quilometragem da motocicleta.

Função B
def calcular_nova_km(moto, nova_km):

Deverá criar uma cópia, modificar a cópia e retornar o novo objeto.

Depois:
1. Crie uma motocicleta com 1500 km.
2. Execute a função A.
3. Verifique a alteração.
4. Execute a função B.
5. Verifique se o objeto original permanece inalterado.
Explique, através de comentários no código, qual função é pura e qual é impura.
'''
from copy import copy

# Classe para criação do objeto moto
class Moto:
    def __init__(self, modelo, quilometragem):
        # Atributos da instância
        self.modelo = modelo
        self.quilometragem = quilometragem

# Função A - para atualizar a quilometragem, atributo da instância
# Como esta função está alterando diretamente o atributo ela é IMPURA.
def atualizar_km(moto, nova_km):
    moto.quilometragem = nova_km


# Função B - para criar uma cópia do objeto e alterar a quilometragem deste novo objeto
# Como esta função não altera o objeto origina e somente a cópia, ela é PURA
def calcular_nova_km(moto, nova_km):
    copia_moto = copy(moto)
    copia_moto.quilometragem = nova_km
    return copia_moto

def apresenta_moto(moto):
    print(f'Modelo: {moto.modelo}')
    print(f'Quilometragem: {moto.quilometragem} km\n')

# Criando um novo objeto moto
moto1 = Moto('Himalayan', 1500)

# Apresentando a moto original
print('moto1 original')
apresenta_moto(moto1)

# Efetuando a alteração com a funçao A e apresentando a alteração
print('moto1 após uso da função A')
atualizar_km(moto1, 2000)
apresenta_moto(moto1)

# Efetuando a função B e apresentando a moto original e a cópia
moto2 = calcular_nova_km(moto1, 4000)
print('moto1 após uso da função B')
apresenta_moto(moto1)
print('moto2 criada com a função B')
apresenta_moto(moto2)
