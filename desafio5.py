# desafio 5

# questão 1
# alterar a ordenação da fronteira para considerar apenas o valor de h

# fronteira.sort(key=lambda no: heuristica_bucareste[no[2]])

# o resultado passa a ser 450 km porque a busca considera apenas
# a estimativa da distância que falta, sem considerar o custo já percorrido.
# esse método é chamado de busca gulosa.


# questão 2
# mover o teste de objetivo para dentro do for, após calcular novo_g

# if vizinho == objetivo:
#     return caminho + [vizinho], novo_g

# o resultado passa a ser 450 km porque o programa encontra Bucareste
# primeiro pelo caminho de Fagaras e encerra a busca antes de comparar
# com o caminho por Pitesti, que possui 418 km.