'''
Exercício 5 – Método especial str()
Intermediário
Objetivo: personalizar a apresentação dos objetos.

Crie uma classe Moto contendo:
- Modelo.
- Ano.
- Cilindrada.
- Cor.

Implemente o método:
__str__(self)

Ele deverá retornar uma string formatada contendo todas as informações.

Exemplo de apresentação:
Himalayan - Ano 2026 - 450 cc - Azul

Depois, crie três objetos e utilize:
print(moto1)
print(moto2)
print(moto3)

Desafio adicional: apresente as informações em várias linhas, utilizando \n dentro da string retornada pelo método __str__().
'''
class Moto:

    # Atributos da instância
    def __init__(self, modelo, ano, cilindrada, cor):
        self.modelo = modelo
        self.ano = ano
        self.cilindrada = cilindrada
        self.cor = cor

    # Métodos da instância
    def __str__(self):
        return (f'Modelo: {self.modelo}\n'
                f'Ano: {self.ano}\n'
                f'Cilindrada: {self.cilindrada} cc\n'
                f'Cor: {self.cor}\n'
                )

moto1 = Moto('Himalayan', 2026, 450, 'Azul')
moto2 = Moto('Hunter', 2022, 350, 'branca')
moto3 = Moto('Guerrilla', 2026, 450, 'yellow')

motos = [moto1, moto2, moto3]

for moto in motos:
    print(moto)
