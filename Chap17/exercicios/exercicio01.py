'''
Exercício 1 – Primeiros passos com herança
Iniciante
Objetivo: compreender como uma classe filha herda atributos e métodos.

Crie duas classes:

Classe Veiculo
- Marca.
- Modelo.
- Ano.
- Método apresentar().
Classe Moto
- Deverá herdar de Veiculo.
- Não deverá implementar novamente os atributos e o método apresentar().

moto1 = Moto(
    'Royal Enfield',
    'Himalayan 450',
    2026
)

Apresente os dados da motocicleta.
Desafio adicional: crie também a classe Carro, herdando de Veiculo.
'''
class Veiculo:

    # Atributos da Instância
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    # Métodos da Instância
    def apresentar(self):
        print(
            f'{self.marca}, {self.modelo}, {self.ano}\n'
        )

# Criando uma classe filha
class Moto(Veiculo):

    def __init__(self, marca, modelo, ano):
        super().__init__(marca, modelo, ano)

class Carro(Veiculo):

    def __init__(self, marca, modelo, ano):
        super().__init__(marca, modelo, ano)

moto1 = Moto(
    'Royal Enfield',
    'Himalayan',
    2026
)

carro1 = Carro(
    'Toyota',
    'Corola',
    2014
)

moto1.apresentar()
carro1.apresentar()

