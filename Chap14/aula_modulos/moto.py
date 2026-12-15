class Moto:

    # Atributos
    def __init__(self, modelo, ano):

        self.modelo = modelo
        self.ano = ano
    
    # Métodos
    def apresentar(self):
        print(f'Modelo: {self.modelo} Ano: {self.ano}')

    