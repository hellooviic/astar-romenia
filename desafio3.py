from mapa import mapa_romenia, heuristica_bucareste

# questão 1 - expandir Sibiu
fronteira = [
    (447, 118, 'Timisoara', ['Arad', 'Timisoara']),
    (449, 75, 'Zerind', ['Arad', 'Zerind'])
]

for vizinho, custo in mapa_romenia['Sibiu']:
    novo_g = 140 + custo
    novo_f = novo_g + heuristica_bucareste[vizinho]
    fronteira.append((novo_f, novo_g, vizinho, ['Arad', 'Sibiu', vizinho]))

fronteira.sort(key=lambda no: no[0])

print('Fronteira ordenada pelo f:')

for item in fronteira:
    print(item[2], item[0])

# Arad apareceu novamente porque ainda não existe
# um controle das cidades que já foram exploradas.


# questão 2 - ordenar pelo g
fronteira = [
    (449, 75, 'Zerind', ['Arad', 'Zerind']),
    (393, 140, 'Sibiu', ['Arad', 'Sibiu']),
    (447, 118, 'Timisoara', ['Arad', 'Timisoara'])
]

fronteira.sort(key=lambda no: no[1])

print()
print('Primeira cidade ordenando pelo g:', fronteira[0][2])

# Zerind sai primeiro porque possui o menor custo percorrido,
# que é de 75 km.