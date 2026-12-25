'''
Intermediário
Exercício 3 – Criando uma linha entre dois pontos
Objetivo: praticar composição e métodos.

Crie uma classe Point e uma classe Line.

A classe Line deverá receber dois objetos Point.
Implemente:

calcular_distancia()

Esse método deverá calcular a distância entre os dois pontos.

Utilize a fórmula:
d = sqrt{(x_2-x_1)^2+(y_2-y_1)^2}

Dica: utilize o módulo math.

Exemplo:
p1 = Point(0, 0)
p2 = Point(3, 4)

linha = Line(p1, p2)

print(linha.calcular_distancia())

Resultado:
5.0
'''
import math

class Point:
    """ Criando classe point """
    
    # Atributos da Instância
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Line:
    """ Criando classe line """
    
    # Atributos da Instância
    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2

    # Método da Instância
    def calcular_distancia(self):
        return math.sqrt((self.p2.x - self.p1.x) ** 2 + (self.p2.y - self.p1.y) ** 2)


p1 = Point(0, 0)
p2 = Point(3, 4)

linha = Line(p1, p2)

print(linha.calcular_distancia())
