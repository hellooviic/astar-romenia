from mapa import mapa_romenia, heuristica_bucareste
from a_estrela import busca_a_estrela

# questão 1 - executar a busca com a heurística zerada
h_zero = {c: 0 for c in mapa_romenia}

caminho, custo = busca_a_estrela(
    'Arad', 'Bucharest', mapa_romenia, h_zero
)

print('Caminho:', ' -> '.join(caminho))
print('Custo:', custo, 'km')

# o custo continua sendo 418 km, mas a busca
# precisa realizar mais iterações.


# questão 2 - testar outras cidades de origem
print()

for origem in ['Lugoj', 'Mehadia', 'Eforie']:
    caminho, custo = busca_a_estrela(
        origem, 'Bucharest', mapa_romenia,
        heuristica_bucareste, mostrar=False
    )

    print('Origem:', origem)
    print('Caminho:', ' -> '.join(caminho))
    print('Custo:', custo, 'km')
    print()


# questão 3 - contar as iterações
# o código da fase 6 já possui a variável iteracao,
# que aumenta em 1 a cada repetição do while.

# para mostrar o total, basta adicionar antes
# do return caminho, g_atual:

# print('Total de iterações:', iteracao)