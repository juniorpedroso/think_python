# Criando a classe pai
class Veiculo:

    def abastecer(self):
        print('Abastecendo o veículo.')

class MotoEletrica(Veiculo):

    def abastecer(self):
        print('Recarregando a bateria da motocicleta.')

veiculo1 = Veiculo()
moto1 = MotoEletrica()

veiculo1.abastecer()
moto1.abastecer()

