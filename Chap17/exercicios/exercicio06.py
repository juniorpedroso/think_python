'''
Exercício 6
Polimorfismo utilizando herança
Intermediário
Objetivo: integrar herança e polimorfismo.

Crie uma classe pai chamada Veiculo.

Crie três classes filhas:
- Moto.
- Carro.
- Caminhao.
Todas deverão possuir o método:

apresentar()

Cada classe deverá apresentar uma mensagem diferente.

Depois, crie uma lista contendo objetos das três classes.

Utilize um laço for para percorrer a lista e executar o método apresentar().

Desafio adicional: crie uma função independente chamada mostrar_veiculo(veiculo) que execute o método apresentar().
'''
# Classe Pai
class Veiculo:

    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def apresentar(self):
        print(
            f'\nMarca: {self.marca}, '
            f'Modelo: {self.modelo}'
        )


# Classe Filha
class Moto(Veiculo):

    def __init__(self, marca, modelo, cilindrada):
        super().__init__(marca, modelo)
        
        # Atributo da Classe Filha
        self.cilindrada = cilindrada

    def apresentar(self):
        super().apresentar()
        print(
            f'Cilindrada: {self.cilindrada} cc'
        )

# Classe Filha
class Carro(Veiculo):

    def __init__(self, marca, modelo, motor):
        super().__init__(marca, modelo)

        # Atributo da Classe Filha
        self.motor = motor

    def apresentar(self):
        super().apresentar()
        print(
            f'Motor: {self.motor}'
        )

# Classe Filha
class Caminhao(Veiculo):

    def __init__(self, marca, modelo, cabine):
        super().__init__(marca, modelo)
        
        # Atributo da Classe Filha
        self.cabine = cabine

    def apresentar(self):
        super().apresentar()
        print(
            f'Tipo de cabine: {self.cabine}'
        )
    
def mostrar_veiculo(veiculo):
    veiculo.apresentar()


# Criando os objetos
moto1 = Moto('Royal Enfield', 'Himalayan', 450)
carro1 = Carro('Toyota', 'Corolla', 2.0)
caminhao1 = Caminhao('Ford', 'Ranger', 'dupla')

# Colocando os objetos em uma lista
minha_garagem = [moto1, carro1, caminhao1]

for meu_veiculo in minha_garagem:
    meu_veiculo.apresentar()

mostrar_veiculo(carro1)

