'''
Exercício 1 – Comparando objetos

Objetivo: compreender identidade e equivalência.

Crie uma classe chamada Moto contendo:
- Modelo.
- Ano.
- Cilindrada.
Crie dois objetos:
moto1 = Moto('Himalayan', 2026, 450)
moto2 = Moto('Himalayan', 2026, 450)

Faça os seguintes testes:
1. Utilize == para comparar os objetos.
2. Utilize is para comparar os objetos.
3. Explique por que os resultados são diferentes.
4. Implemente o método especial __eq__() para comparar os atributos dos objetos.
Resultado esperado depois da implementação de __eq__():

moto1 == moto2  → True
moto1 is moto2  → False
'''
class Moto:
    """ Classe Moto """
    def __init__(self, modelo, ano, cilindrada):
       self.modelo = modelo
       self.ano = ano
       self.cilindrada = cilindrada

    # def __eq__(self, outra_moto):
    #     return (self.modelo == outra_moto.modelo and
    #             self.ano == outra_moto.ano and
    #             self.cilindrada == outra_moto.cilindrada)
        
        

moto1 = Moto('Himalayan', 2026, 450) 
moto2 = Moto('Himalayan', 2026, 450)

# O operador ==	verifica se os objetos são equivalentes, conforme a regra de igualdade definida pela classe.
# Aqui os objetos são diferentes porque, por padrão, 
# Python verifica se os objetos são o mesmo objeto, e não se seus atributos são iguais.

# Mas quando altero o método __eq__ então este operador retorna True
print(f'moto1 == moto2 {moto1 == moto2}')

# O operado is	verifica se as duas variáveis apontam para exatamente o mesmo objeto.
# São dois objetos diferentes.
print(f'moto1 is moto2 {moto1 is moto2}')
