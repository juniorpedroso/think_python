'''
Exercício 3 – Métodos estáticos
Intermediário
Objetivo: compreender a utilização de @staticmethod.

Crie uma classe chamada Moto.

Implemente um método estático:

calcular_distancia(velocidade, horas)

O método deverá calcular a distância percorrida

Fórmula: 
Distância = Velocidade X Tempo

Depois, faça as seguintes operações:
1. Calcule a distância percorrida a 80 km/h durante 3 horas.
2. Calcule a distância percorrida a 100 km/h durante 2,5 horas.
3. Chame o método utilizando o nome da classe, sem criar objetos.
Desafio adicional: crie outro método estático chamado converter_km_milhas(km) que converta quilômetros em milhas.

1 milha = 1,60934 Km

'''
class Moto:

    def __init__(self, modelo):

        # Atributos da instância
        self.modelo = modelo
    
    @staticmethod
    def calcular_distancia(velocidade, horas):
        distancia = velocidade * horas
        return distancia

    @staticmethod
    def converter_km_milhas(km):
        milhas = km / 1.60934
        return milhas

moto = Moto('Classic')

# 1. Calcule a distância percorrida a 80 km/h durante 3 horas.
distancia1 = moto.calcular_distancia(80, 3)
print(distancia1)

# 2. Calcule a distância percorrida a 100 km/h durante 2,5 horas.
distancia2 = moto.calcular_distancia(100, 2.5)
print(distancia2)

# 3. Chame o método utilizando o nome da classe, sem criar objetos.
distancia3 = Moto.calcular_distancia(50, 2)
print(distancia3)

# Conversão de km em milhas
milhas = moto.converter_km_milhas(20)
print(f'20 km é equivalente a {milhas:.2f} milhas.')
