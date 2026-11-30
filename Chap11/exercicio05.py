'''
Exercício 5 – Função retornando uma tupla
Intermediário
Crie uma função chamada calcular_moto().

Ela deverá receber dois parâmetros:
- Quantidade de combustível no tanque.
- Consumo médio da motocicleta em km/l.
A função deverá calcular:
1. Autonomia estimada.
2. Quantidade de combustível.
3. Distância que pode ser percorrida com metade do tanque.
A função deverá retornar os três resultados em uma tupla.

Depois, receba os três valores em variáveis separadas e imprima os resultados.
Exemplo de entrada:
combustivel = 17
consumo = 25

Resultado esperado:
Autonomia total: 425 km
Combustível: 17 litros
Autonomia com meio tanque: 212.5 km

Dica: utilize return seguido dos três valores separados por vírgulas.
'''
combustivel = 17
consumo = 25

def calcular_moto(qtd_comb, cons_medio):
    autonomia = qtd_comb * cons_medio
    autonomia_meio = (qtd_comb / 2) * cons_medio
    return autonomia, qtd_comb, autonomia_meio

metricas_moto = calcular_moto(combustivel, consumo)
print(f'\nAutonomia total: {metricas_moto[0]}')
print(f'Combustível: {metricas_moto[1]}')
print(f'Autonomia com meio tanque: {metricas_moto[2]}')
