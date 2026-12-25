'''
Ordem de resolução de métodos (MRO)
'''
class Veiculo:

    def apresentar(self):
        print('Classe Veiculo')


class Moto(Veiculo):

    def apresentar(self):
        print('Classe Moto')

print(Moto.mro())
ordem = Moto.mro()

for seq in ordem:
    print(seq)

