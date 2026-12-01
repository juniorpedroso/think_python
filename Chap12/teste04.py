import unicodedata

caracteres = "Himalayan, Interceptor! Meteor."

for caractere in caracteres:
    categoria = unicodedata.category(caractere)

    if categoria.startswith("P"):
        print(caractere)