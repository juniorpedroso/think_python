# Métodos que modificam objetos
class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def translate(self, dx, dy):
        self.x += dx
        self.y += dy

    def __str__(self):
        return f'Point({self.x}, {self.y})'


class Line:

    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2

    def __str__(self):
        return f'Line({self.p1}, {self.p2})'

    

ponto = Point(10, 20)

print(ponto)

ponto.translate(5, 10)

print(ponto)

"""
O que precisamos aprender aqui?

Uma classe pode possuir atributos que são objetos de outras classes.

Isso é chamado de composição de objetos.
"""

ponto1 = Point(0, 0)
ponto2 = Point(100, 50)

linha = Line(ponto1, ponto2)

print(linha)