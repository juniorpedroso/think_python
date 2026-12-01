palavras = ["moto", "motocicleta", "carro", "Himalayan"]
ordenadas = sorted(palavras,key=len)
print(ordenadas)

texto = "Himalayan—Interceptor—Meteor"
texto = texto.replace('—', ' ')
print(texto)

palavra = '!!Himalayan!!!'
limpa = palavra.strip('!')
print(limpa)
