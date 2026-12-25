'''
Criando uma classe Rectangle (Retângulo)

O capítulo também apresenta a classe Rectangle.

Um retângulo pode ser representado por:
- Largura.
- Altura.
- Posição do canto superior esquerdo.
A posição será representada por um objeto Point.
'''
class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def translate(self, dx, dy):
        self.x += dx
        self.y += dy

    def __str__(self):
        return f'Point({self.x}, {self.y})'


class Rectangle:

    def __init__(self, largura, altura, canto):
        self.largura = largura
        self.altura = altura
        self.canto = canto

    def __str__(self):
        return (
            f'Rectangle({self.largura}, '
            f'{self.altura}, {self.canto})'
        )

    # Modificando um retângulo
    # Vamos criar dois métodos.

    # Método grow()
    # Aumenta a largura e a altura do retângulo.
    def grow(self, dlargura, daltura):
        self.largura += dlargura
        self.altura += daltura

    # Método translate()
    # Desloca o retângulo para outra posição.
    def translate(self, dx, dy):
        self.canto.translate(dx, dy)


print('Criando um retângulo:')
canto = Point(30, 20)
retangulo = Rectangle(100, 50, canto)
print(retangulo)
print()

# Após o uso de grow()
print('Aumentando o retânculo com o método grow()')
retangulo.grow(60, 40)
print(retangulo)
print()

# Após o uso de translate()
print('Deslocando o retânculo com o método translate()')
retangulo.translate(30, 20)
print(retangulo)
print()
