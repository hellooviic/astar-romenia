from fase2_caminhos import custo_do_caminho, mostrar_g_h_f

# questão 1 - calcular o custo do caminho
caminho = ['Arad', 'Timisoara', 'Lugoj', 'Mehadia',
           'Drobeta', 'Craiova', 'Pitesti', 'Bucharest']

print()
print('Caminho:', ' -> '.join(caminho))
print('Custo total:', custo_do_caminho(caminho), 'km')


# questão 2 - mostrar os valores de g, h e f
print()
mostrar_g_h_f(caminho)

# o valor de f passa de 418 em Timisoara,
# onde g = 118 e h = 329, totalizando 447.