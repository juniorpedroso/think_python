'''
Exercício 5 – Métodos que modificam objetos
Intermediário

Objetivo: compreender a diferença entre modificar um objeto e retornar outro.

Crie uma classe Moto contendo:
- Modelo.
- Quilometragem.
Implemente dois métodos:

atualizar_km(valor)

Deverá modificar a quilometragem do objeto original.

nova_moto_com_km(valor)

Deverá retornar uma nova motocicleta com a quilometragem informada, sem modificar a original.

Teste os dois métodos e observe as diferenças.
'''
from copy import deepcopy

class Moto:
    """ Classe Moto """

    # Atributos da Instância
    def __init__(self, modelo, quilometragem):
        self.modelo = modelo
        self.quilometragem = quilometragem

    # Métodos da Instância

    # Método para mostrar a moto
    def __str__(self):
        return f'{self.modelo}, {self.quilometragem} km'
    
    # Método para atualizar o km
    def atualizar_km(self, novo_km):

        if novo_km is None:
            print('Nova quilometragem não foi preenchida')
        
        if novo_km < self.quilometragem:
            print('Nova quilometragem é menor que a cadastrada. Não foi atualizada')
        
        elif novo_km == self.quilometragem:
            print('Nova quilometragem é igual a cadastrada. Não foi atualizada')
                
        else:
            self.quilometragem = novo_km

    # Método para criar uma cópia da moto com nova quuilometragem
    def nova_moto_com_km(self, novo_km):
        nova_moto = deepcopy(self)
        nova_moto.atualizar_km(novo_km)
        return nova_moto

# Criando a moto1
moto1 = Moto('Himalayan', 6000)

print(f'Quilometragem inicial: {moto1}')

# Atualizando a moto1
moto1.atualizar_km(6500)

print(f'Após atualização: {moto1}')

# Criando uma cópia com nova quilometragem
moto2 = moto1.nova_moto_com_km(10000)

print(f'\nMoto original: {moto1}')
print(f'Moto cópia: {moto2}')
