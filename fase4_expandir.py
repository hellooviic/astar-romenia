# -*- coding: utf-8 -*-
# fase4_expandir.py — Fase 4: transformar a expansão em função e repetir à mão.
# Rode com: python fase4_expandir.py

# ----- PASSO 1: importar os dados -----
from mapa import mapa_romenia, heuristica_bucareste


# ----- PASSO 2: função que mostra a fronteira de forma resumida -----
# mostra as cidades que estão na fronteira e o valor de f de cada uma

def mostrar_fronteira(fronteira):
    """Imprime cada nó da fronteira como Cidade(f=...)."""
    partes = []
    for f, g, cidade, caminho in fronteira:
        partes.append(f'{cidade}(f={f})')
    print(' fronteira:', ', '.join(partes))


# ----- PASSO 3: função que expande um nó -----
# recebe o nó atual e procura as cidades vizinhas que ainda não foram exploradas
def expandir(no, explorados):
    """Devolve a lista de nós filhos, pulando cidades já exploradas."""
    f_atual, g_atual, cidade_atual, caminho = no
    filhos = []
    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        if vizinho in explorados:
            continue
        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]
        filhos.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return filhos


# ----- PASSO 4: preparar a fronteira e o conjunto de explorados -----
# a busca começa em Arad e inicialmente nenhuma cidade foi explorada
inicio = 'Arad'
fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
explorados = set()


# ----- PASSO 5: repetir três rodadas à mão (ainda sem while) -----
# repete a busca três vezes, escolhendo sempre o nó com menor valor de f
for rodada in [1, 2, 3]:
    fronteira.sort(key=lambda no: no[0])
    no = fronteira.pop(0)
    cidade = no[2]
    # adiciona a cidade atual ao conjunto de cidades já exploradas
    explorados.add(cidade)
    print(f'Rodada {rodada}: expandindo {cidade} (f={no[0]}, g={no[1]})')
    # adiciona os novos caminhos à fronteira
    fronteira = fronteira + expandir(no, explorados)
    mostrar_fronteira(fronteira)
    print(' explorados:', sorted(explorados))
    print()


# prints adicionais
print('Quantidade de cidades exploradas:', len(explorados))
print('Quantidade de nós restantes na fronteira:', len(fronteira))

print()
print('Caminho percorrido até a última cidade explorada:', ' -> '.join(no[3]))
print('Distância percorrida até essa cidade:', no[1], 'km')