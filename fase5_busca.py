# -*- coding: utf-8 -*-
# fase5_busca.py — Fase 5: o laço while que repete a expansão até chegar.
# Rode com: python fase5_busca.py

# ----- PASSO 1: importar os dados -----
from mapa import mapa_romenia, heuristica_bucareste


# ----- PASSO 2: a função de busca A* -----

# recebe a cidade inicial e a cidade de destino para encontrar o melhor caminho
def busca_a_estrela(inicio, objetivo):
    """Devolve (caminho, custo) do melhor caminho, ou (None, infinito)."""
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    # enquanto existirem cidades na fronteira, a busca continua
    while fronteira:
        # escolhe o nó de menor f
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        # teste de objetivo: feito ao RETIRAR o nó, não ao gerar
        if cidade_atual == objetivo:
            return caminho, g_atual

        # cidade já explorada por um caminho melhor: descarta
        if cidade_atual in explorados:
            continue

        # guarda a cidade atual para evitar que ela seja explorada novamente
        explorados.add(cidade_atual)

        # gera os filhos e coloca na fronteira
        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:

                # soma a distância já percorrida com o custo da próxima estrada
                novo_g = g_atual + custo_estrada

                # calcula o custo estimado até o destino
                novo_f = novo_g + heuristica_bucareste[vizinho]

                # adiciona a cidade vizinha e o novo caminho na fronteira
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    # se não encontrar nenhum caminho, retorna None e infinito
    return None, float('inf')


# ----- PASSO 3: chamar a função e mostrar o resultado -----
caminho, custo = busca_a_estrela('Arad', 'Bucharest')
print('Caminho:', ' -> '.join(caminho))
print('Custo :', custo, 'km')
print('Passos :', len(caminho) - 1, 'estradas')


# prints adicionais
print()
print('Cidade de origem:', caminho[0])
print('Cidade de destino:', caminho[-1])
print('Quantidade de cidades no caminho:', len(caminho))

# teste para encontrar o melhor caminho saindo de outra cidade
print()
caminho_teste, custo_teste = busca_a_estrela('Sibiu', 'Bucharest')
print('Caminho saindo de Sibiu:', ' -> '.join(caminho_teste))
print('Custo:', custo_teste, 'km')