import hashlib

def calcular_hash(caminho):

    with open(caminho, 'rb') as arquivo:
        dados = arquivo.read()

    resultado = hashlib.md5(dados)

    return resultado.hexdigest()

hash1 = calcular_hash('foto1.jpeg')
hash2 = calcular_hash('foto3.jpeg')

print(hash1)
print(hash2)
