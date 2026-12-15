class Moto:
    """ Representa uma motocicleta """
    # Atributos
    def __init__(self, modelo, ano, cilindrada, km=0):
        self.modelo = modelo
        self.ano = ano
        self.cilindrada = cilindrada
        self.quilometragem = km

    # Métodos
    def apresentar_moto(self):
        print(f'Modelo: {self.modelo}')
        print(f'Ano: {self.ano}')
        print(f'cilindrada: {self.cilindrada} cc')
        print(f'Quilometragem: {self.quilometragem} km')

    def atualizar_km(self, nova_km):
        if nova_km >= self.quilometragem:
            self.quilometragem = nova_km
            print("Quilometragem atualizada") 

        else:
            print("A nova quilometragem não poder ser menor que a atual")

# Cria um objeto moto1 e passa os seus atributos
moto1 = Moto('Himalayan 450', 2026, 450, 3500)
moto2 = Moto('Super Meteor 650', 2026, 650)

# Usa o método para apresentar a moto
moto1.apresentar_moto()

# Usa o método para atualizar o km
moto1.atualizar_km(3560)

# Usa o método para apresentar a moto
moto1.apresentar_moto()
moto2.apresentar_moto()
