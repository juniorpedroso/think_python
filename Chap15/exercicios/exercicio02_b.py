
class Moto:
    """Classe Moto"""

    def __init__(self, modelo, quilometragem, consumo_medio=0):
        self.modelo = modelo
        self.quilometragem = quilometragem
        self.consumo_medio = consumo_medio

    def calcular_autonomia(self, litros):
        if litros <= 0:
            return 0

        autonomia = self.consumo_medio * litros
        return autonomia

    def calcular_consumo(self, distancia, litros_consumidos):
        if distancia <= 0 or litros_consumidos <= 0:
            return 0

        self.consumo_medio = distancia / litros_consumidos
        return self.consumo_medio


# Criando o objeto
moto = Moto('Himalayan', 3000)

# Calculando o consumo médio
consumo_medio = moto.calcular_consumo(225, 9)

# Calculando a autonomia
autonomia = moto.calcular_autonomia(15)

# Apresentando os resultados
print(f'Modelo: {moto.modelo}')
print(f'Quilometragem: {moto.quilometragem} km')
print('Combustível: 15 litros')
print(f'Consumo médio: {consumo_medio:.2f} km/l')
print(f'Autonomia: {autonomia:.2f} km')
