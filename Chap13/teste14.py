import hashlib

texto = b'Himalayan 450'

resultado = hashlib.md5(texto)

print(resultado.hexdigest())
