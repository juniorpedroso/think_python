'''
Exercício 4 – Objetos mutáveis e cópias
Objetivo: compreender a diferença entre modificar e copiar objetos.

Crie uma motocicleta:
moto1.modelo = 'Himalayan'
moto1.quilometragem = 1500

1. Crie uma cópia utilizando copy().
2. Altere a quilometragem da cópia para 2500.
3. Apresente a quilometragem original.
4. Apresente a quilometragem da cópia.
5. Utilize is para verificar se os objetos são iguais.

Desafio adicional: crie uma função chamada atualizar_moto() que receba uma motocicleta e uma nova quilometragem, faça uma cópia do objeto, atualize a cópia e retorne o novo objeto.
'''
from copy import copy

# Classe Moto
class Moto:
    def __init__(self, modelo, quilometragem):
        # Atributos da instância
        self.modelo = modelo
        self.quilometragem = quilometragem

# Função para apresentar a moto
def apresenta_moto(moto):
    print(f'Modelo: {moto.modelo} Quilometragem: {moto.quilometragem}')

# Função para copiar um objeto, atualizá-lo e retornar a cópia
def atualizar_moto(moto, nova_km):
    copia_moto = copy(moto)
    copia_moto.quilometragem = nova_km
    return copia_moto

# Criando o objeto moto1
moto1 = Moto('Himalayan', 1500)

# Criando uma cópia de moto1
moto2 = copy(moto1)

# Alterando o atributo de moto2
moto2.quilometragem = 2500

# Apresentando os dois objetos
print('Apresentando os dois objetos moto1 e moto2')
apresenta_moto(moto1)
apresenta_moto(moto2)

# Utilizando a função de atualizar moto e apresentado a nova cópia
print('Apresentando o novo objeto após uso da função de atualizar_moto')
moto3 = atualizar_moto(moto1, 4000)
apresenta_moto(moto3)

print('\nComparando os objetos:')

print(f'moto1 é moto2? {moto1 is moto2}')
print(f'moto1 é moto3? {moto1 is moto3}')

print(f'modelos iguais? {moto1.modelo == moto2.modelo}')
