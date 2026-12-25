'''
Exercício 5
Especialização de classes
Intermediário
Objetivo: criar classes especializadas utilizando herança.

Crie uma classe Moto com:
- Modelo.
- Cilindrada.
- Quilometragem.
Implemente:

apresentar()

Agora crie duas classes filhas:

MotoViagem
- Autonomia.
- Método calcular_distancia().
MotoEsportiva
- Potência.
- Método apresentar_potencia().
Utilize super() nos construtores.

Exemplo:

himalayan = MotoViagem(
    'Himalayan 450',
    450,
    1500,
    400
)

O método calcular_distancia() deverá apresentar a autonomia cadastrada.
'''
# Classe Pai
class Moto:

    def __init__(self, modelo, cilindrada, quilometragem):
        self.modelo = modelo
        self.cilindrada = cilindrada
        self.quilometragem = quilometragem


    def apresentar(self):
        print(
            f'\nModelo: {self.modelo}, '
            f'Cilindrada: {self.cilindrada} cc, '
            f'Quilometragem: {self.quilometragem} km'
        )


# Classe Filha
class MotoViagem(Moto):

    def __init__(self, modelo, cilindrada, quilometragem, autonomia):
        super().__init__(modelo, cilindrada, quilometragem)
        
        # Atributo da Classe Filha
        self.autonomia = autonomia

    # Método da Instância
    def calcular_distancia(self):
        print(
            f'A autonomia desta moto é de {self.autonomia} km'
        )


# Classe Filha
class MotoEsportiva(Moto):

    def __init__(self, modelo, cilindrada, quilometragem, potencia):
        super().__init__(modelo, cilindrada, quilometragem)
        
        # Atributo da Classe Filha
        self.potencia = potencia

    # Método da Instância
    def apresentar_potencia(self):
        print(
            f'A potência desta moto é de {self.potencia} cv'
        )

moto1 = Moto('Classic', 350, 9000)
moto2 = MotoViagem('Himalayan', 450, 13000, 400)
moto3 = MotoEsportiva('CBR1000RR Fireblade', 1000, 4000, 216)

moto1.apresentar()

moto2.apresentar()
moto2.calcular_distancia()

moto3.apresentar()
moto3.apresentar_potencia()
