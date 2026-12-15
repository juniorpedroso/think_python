'''
Exercício 2 – Métodos que retornam valores
Básico
Objetivo: praticar return dentro de métodos.

Crie uma classe Moto contendo:
- Modelo.
- Quilometragem.
- Consumo médio.

Crie um método

calcular_autonomia()

Ele deverá calcular quantos quilômetros a motocicleta consegue percorrer com o combustível disponível.
Utilize a seguinte fórmula:

Autonomia = Litros X Consumo

Modelo: Himalayan
Combustível: 15 litros
Consumo médio: 25 km/l
Autonomia: 375 km

Desafio adicional: crie outro método chamado calcular_consumo() que receba a distância percorrida e a quantidade de litros consumidos e retorne o consumo médio.
'''

class Moto:
    """ Classe Moto """

    # Atributos da instância
    def __init__(self, modelo, quilometragem, consumo_medio):
        self.modelo = modelo
        self.quilometragem = quilometragem
        self.consumo_medio = consumo_medio

    # Métodos da instância
    def calcular_autonomia(self, litros):
        autonomia = self.consumo_medio * litros
        return autonomia

    def calcular_consumo(self, distancia, litros_consumidos):
        self.consumo_medio = distancia / litros_consumidos
        return self.consumo_medio
    
moto = Moto('Himalayan', 3000,25)

consumo_medio = moto.calcular_consumo(225,9)

autonomia = moto.calcular_autonomia(15)

print(f'Modelo: {moto.modelo}')
print('Combustível: 15 litros')
print(f'Consumo médio: {consumo_medio} km/L')
print(f'Autonomia: {autonomia} km')
      