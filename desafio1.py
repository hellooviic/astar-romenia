from mapa import mapa_romenia, heuristica_bucareste

# questão 1 - cidades que possuem apenas uma estrada
print('Cidades com apenas uma estrada:')

for cidade in mapa_romenia:
    if len(mapa_romenia[cidade]) == 1:
        print(cidade)


# questão 2 - cidades com h menor que 200 km
print()
print('Cidades com h menor que 200 km:')

for cidade in heuristica_bucareste:
    if heuristica_bucareste[cidade] < 200:
        print(cidade, heuristica_bucareste[cidade], 'km')


# questão 3 - descobrir a estrada mais longa
maior_custo = 0
estrada = ''

for cidade in mapa_romenia:
    for vizinho, custo in mapa_romenia[cidade]:
        if custo > maior_custo:
            maior_custo = custo
            estrada = cidade + ' -> ' + vizinho

print()
print('Estrada mais longa:', estrada)
print('Distância:', maior_custo, 'km')