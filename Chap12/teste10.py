import random

motos = ["Himalayan", "Interceptor", "Meteor"]

pesos = [70, 20, 10]

resultado = random.choices(motos, weights=pesos, k=5)

print(resultado)


random.seed(10)

print(random.choice([1, 2, 3, 4, 5]))
print(random.choice([1, 2, 3, 4, 5]))