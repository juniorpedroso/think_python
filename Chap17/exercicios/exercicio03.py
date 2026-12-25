'''
Exercício 3 – Sobrescrita de métodos
Intermediário
Objetivo: compreender o funcionamento de Method Overriding.

Crie uma classe Veiculo com o método:

abastecer()

Esse método deverá apresentar:
Abastecendo o veículo.

Agora crie duas classes filhas:
- Moto.
- MotoEletrica.
Sobrescreva o método abastecer():

Na classe Moto:

Abastecendo com combustível.

Na classe MotoEletrica:

Recarregando a bateria.

Crie objetos das três classes e execute o método.

Desafio adicional: na classe Moto, utilize super() para executar o método original antes de apresentar a mensagem específica.
'''
class Veiculo:
    """ Classe Veículo (Pai) """
    
    def abastecer(self):
        print('Abastecendo o veículo')

class Moto(Veiculo):
    """ Classe Moto (Filha) """

    def __init__(self):
        super().__init__()

    def abastecer(self):
        super().abastecer()
        print('Abastecendo com combustível')

class MotoEletrica(Veiculo):
    """ Classe MotoElétrica (Filha) """

    def abastecer(self):
        print('Recarregando a bateria')

veiculo1 = Veiculo()
moto1 = Moto()
motoeletrica1 = MotoEletrica()

print('veiculo1')
veiculo1.abastecer()
print('\nmoto1')
moto1.abastecer()
print('\nmotoeletrica')
motoeletrica1.abastecer()

