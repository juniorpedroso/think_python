'''
Exercício 2 – Utilizando super()
Iniciante
Objetivo: praticar a inicialização de uma classe filha.

Crie uma classe Veiculo com:
- Marca.
- Modelo.
- Ano.
Crie uma classe Moto que herde de Veiculo e acrescente:
- Cilindrada.
- Quilometragem.
Utilize super() para inicializar os atributos da classe pai.

Exemplo:
moto1 = Moto(
    'Royal Enfield',
    'Himalayan 450',
    2026,
    450,
    1500
)

Implemente um método chamado:
apresentar_moto()
Ele deverá apresentar todos os atributos.
'''

# Classe Pai
class Veiculo:
    # Atributos da Classe Pai
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

# Classe Filha
class Moto(Veiculo):
    
    def __init__(self, marca, modelo, ano, cilindrada, quilometragem):
        super().__init__(marca, modelo, ano)
        
        # Atributos adicionais da Classe Filha
        self.cilindrada = cilindrada
        self.quilometragem = quilometragem

    def apresentar_moto(self):
        print(
            f'''
    Marca: {self.marca} 
    Modelo: {self.modelo}
    Ano: {self.ano}
    Cilindrada: {self.cilindrada} cc
    Quilometragem: {self.quilometragem} km
        ''')


moto1 = Moto(
    'Royal Enfield',
    'Himalayan 450',
    2026,
    450,
    1500
)

moto1.apresentar_moto()
