'''
Cópias de objetos
9. Shallow Copy – Cópia superficial
Agora chegamos a um conceito muito importante.

Imagine que temos um retângulo e queremos criar uma cópia dele.

Podemos utilizar o módulo copy:
'''
from copy import copy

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


from copy import copy, deepcopy

box1 = Rectangle(100, 50, Point(30, 20))


#*********************************
# Shallow Copy – Cópia superficial
#*********************************

box2 = copy(box1)

print(box1 is box2)

print(box1.canto is box2.canto)

from copy import deepcopy


#*******************************
# 10. Deep Copy – Cópia profunda
#*******************************

box1 = Rectangle(100, 50, Point(30, 20))

box2 = deepcopy(box1)

print(box1 is box2)

print(box1.canto is box2.canto)