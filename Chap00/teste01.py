lista1 = [1, 2, 3, 4, 5, 6, 7, 8]

lista2 = [x * 2 for x in lista1]

print(lista2)

frutas = ['banana', 'laranja', 'pera', 'abacate', 'abacaxi']
lista = [fruta for fruta in frutas if fruta[0] == 'a'] 
print(lista)

numeros = [60, 100, 200, 1000]
com_desc = map(lambda x : x * 0.30, numeros)
print(list(com_desc))
