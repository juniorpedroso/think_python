'''
Exercício 4 – Cópia superficial e profunda
Intermediário

Objetivo: compreender copy() e deepcopy().

Crie uma classe Moto contendo:
- Modelo.
- Ano.
- Lista de acessórios.
Exemplo:

moto1 = Moto(
    'Himalayan',
    2026,
    ['Protetor de motor', 'Bauleto']
)

Agora:
1. Crie uma cópia utilizando copy().
2. Crie outra cópia utilizando deepcopy().
3. Acrescente um acessório à lista da primeira motocicleta.
4. Observe o que acontece com as outras motocicletas.
5. Explique a diferença entre os resultados.
Atenção: o objetivo é perceber que a lista de acessórios também é um objeto e pode ser compartilhada.

'''
from copy import copy, deepcopy

class Moto:
    """ Classe de Moto """
    def __init__(self, modelo, ano, lista_acessorios):
        self.modelo = modelo
        self.ano = ano
        self.lista_acessorios = lista_acessorios

    def __str__(self):
        return f'{self.modelo}, {self.ano}, {self.lista_acessorios}'

moto1 = Moto(
    'Himalayan',
    2026,
    ['Protetor de motor', 'Bauleto']
)

# Criando a cópia com copy
copia1 = copy(moto1)

# Criando a cópia usando deepcopy
copia2 = deepcopy(moto1)

# Adicionando acessório a moto1
moto1.lista_acessorios.append('GPS')
moto1.modelo = 'Himalayan 450'

# Impressão da moto1
print(f'moto1 {moto1}')

# Impressão da copia1, onde verifica-se que os atributos modelo e ano são independentes,
# porém o atributo lista_acessorios, que é uma lista, continua sendo o mesmo objeto
print(f'copia1 {copia1}')

# Impressão da copia2, que é possível ver que realmente é um objeto novo.
print(f'copia2 {copia2}')
