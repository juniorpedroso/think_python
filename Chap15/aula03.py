class Moto:

    def __init__(self, modelo, ano):
        self.modelo = modelo
        self.ano = ano

    def __str__(self):
        return f'{self.modelo} - Ano {self.ano}'


moto1 = Moto('Himalayan', 2026)

print(moto1)
