import matplotlib.pyplot as plt
import random
import math
import sys
NUMERO_PONTOS = 30
NUMERO_CLUSTERS = 3

def printa_separador():
    separator = "#"
    print(separator*15)

def get_random_num(seed : int, a : int, c : int, m : int) -> int:
    return ((a * seed + c) % m) 

def get_random_list(seed : int, a : int, c : int, m : int, n : int):
    list = []
    list.append(get_random_num(seed, a, c, m))
    for _ in range(n-1):
        list.append((a*list[-1]+c) % m)
    return list

def gera_pontos_aleatorios(seed : int, n : int) -> list:
    # cada ponto usa 2 números do LCG (um para x, outro para y)
    numeros = get_random_list(seed, 1664525, 1013904223, 2**32, 2 * n)

    pontos = []
    for i in range(n):
        # % 21 -> [0, 20] ; - 10 -> [-10, 10]
        x = numeros[2 * i]     % 21 - 10
        y = numeros[2 * i + 1] % 21 - 10
        pontos.append((x, y))

    return pontos

def plota_lista_pontos(lista : list, titulo : str):
    coord_x = []
    coord_y = []

    for x in lista:
        coord_x.append(x[0])
        coord_y.append(x[1])

    plt.figure()
    plt.title(titulo)
    plt.scatter(coord_x, coord_y, color="blue", marker="o")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.show()

def plota_pontos_centrodes(lista_pontos : list, lista_centroides : list, titulo : str):
    
    coord_x_pts = []
    coord_y_pts = []

    for i in range (len(lista_pontos)):
        coord_x_pts.append(lista_pontos[i][0])
        coord_y_pts.append(lista_pontos[i][1])

    coord_x_cent = []
    coord_y_cent = []

    for i in range (len(lista_centroides)):
        coord_x_cent.append(lista_centroides[i][0])
        coord_y_cent.append(lista_centroides[i][1])

    plt.figure()
    plt.title(titulo)
    plt.scatter(coord_x_pts, coord_y_pts, color="blue", marker="o", label="Pontos")
    plt.scatter(coord_x_cent, coord_y_cent,
                color="red", marker="X", s=200,   
                edgecolors="black", zorder=3,      
                label="Centróides")

    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.legend()
    plt.show()

def plota_pontos_clusters(lista_pontos : list, lista_centroides : list, lista_clusters, titulo : str):

    coord_x_pts = []
    coord_y_pts = []

    for i in range (len(lista_pontos)):
        coord_x_pts.append(lista_pontos[i][0])
        coord_y_pts.append(lista_pontos[i][1])

    coord_x_cent = []
    coord_y_cent = []

    for i in range (len(lista_centroides)):
        coord_x_cent.append(lista_centroides[i][0])
        coord_y_cent.append(lista_centroides[i][1])

    # colormap categórico: cmap(i) devolve uma cor distinta para o cluster i (até 10)
    cmap = plt.cm.tab10

    # cor de cada ponto = cor do cluster a que ele pertence
    cor_dos_pontos = [cmap(lista_clusters[i]) for i in range(len(lista_pontos))]
    # cor de cada centróide = cor do seu próprio cluster (centróide j -> cmap(j))
    cor_dos_centroides = [cmap(j) for j in range(len(lista_centroides))]

    plt.figure()
    plt.title(titulo)
    plt.scatter(coord_x_pts, coord_y_pts, c=cor_dos_pontos, marker="o")
    plt.scatter(coord_x_cent, coord_y_cent,
                c=cor_dos_centroides, marker="X", s=200,
                edgecolors="black", zorder=3)
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.show()

def calcula_distancia_euclidiana(p1 : tuple, p2 : tuple):
    return math.sqrt(math.pow(p1[0] - p2[0], 2) + math.pow(p1[1] - p2[1], 2))

def gera_matriz_distancia(lista_pontos : list, lista_centroides : list) -> list:
    matrz_distancia = []

    for i in range (len(lista_pontos)):
        list_dist_ponto_centro = []
        ponto = lista_pontos[i]
        for j in range (len(lista_centroides)):
            centroide = lista_centroides[j]
            distancia = calcula_distancia_euclidiana(ponto, centroide)
            list_dist_ponto_centro.append(distancia)

        matrz_distancia.append(list_dist_ponto_centro)

    return matrz_distancia

def printa_matriz_distancia(matriz : list, lista_pontos : list, lista_centroides : list):
    LARG = 12  # largura de cada coluna (formatação, não tem relação com as contagens)

    # cabeçalho: um rótulo por centróide (coluna)
    cabecalho = " " * 9 + "|"
    for j in range(NUMERO_CLUSTERS):
        cabecalho += f"C{j}{lista_centroides[j]}".rjust(LARG)
    print(cabecalho)
    print("-" * len(cabecalho))

    # uma linha por ponto
    for i in range(NUMERO_PONTOS):
        rotulo = f"P{i}{lista_pontos[i]}"
        linha = f"{rotulo:<9}|"
        for j in range(NUMERO_CLUSTERS):
            linha += f"{matriz[i][j]:>{LARG}.2f}"
        print(linha)

def define_clusters(matriz_dist) -> list:
    lista_clusters = []

    for i in range(len(matriz_dist)):

        ponto = matriz_dist[i]
        dist_centroide = ponto[0]
        centroide = 0

        for j in range(len(ponto)):
            if (ponto[j] < dist_centroide):
                centroide = j
                dist_centroide = ponto[j]

        lista_clusters.append(centroide)
    
    return lista_clusters

def printa_clusters(lista_clusters : list, lista_pontos : list, lista_centroides : list):
    LARG = 14  # largura das colunas (formatação)

    # cabeçalho
    cabecalho = f"{'Ponto':<9}|" + f"{'Cluster':>9}" + f"{'Centróide':>{LARG}}"
    print(cabecalho)
    print("-" * len(cabecalho))

    # uma linha por ponto
    for i in range(NUMERO_PONTOS):
        c = lista_clusters[i]                       # índice do cluster do ponto i
        rotulo_ponto = f"P{i}{lista_pontos[i]}"
        linha = f"{rotulo_ponto:<9}|" + f"{f'C{c}':>9}" + f"{f'{lista_centroides[c]}':>{LARG}}"
        print(linha)

def atualiza_centroides(lista_pontos : list, lista_centroides : list, lista_clusters : list):
    novos_centroides = []
    for i in range (NUMERO_CLUSTERS):

        x = 0
        y = 0
        numero_pontos_cluster = 0

        for j in range (len(lista_pontos)):

            if lista_clusters[j] == i:
                numero_pontos_cluster += 1
                x += lista_pontos[j][0]
                y += lista_pontos[j][1]
        
        if numero_pontos_cluster == 0:           # cluster vazio: mantém o centróide antigo
            novos_centroides.append(lista_centroides[i])
            continue

        coord_x_novo = x / numero_pontos_cluster
        coord_y_novo = y / numero_pontos_cluster
        ponto = (coord_x_novo, coord_y_novo)
        novos_centroides.append(ponto)
        
    return novos_centroides

def main():

    lista_pontos = gera_pontos_aleatorios(random.randint(1, sys.maxsize), NUMERO_PONTOS)
    print("Pontos gerados pelo LCG:", lista_pontos)
    
    plota_lista_pontos(lista_pontos, "Dispersão Inicial")

    printa_separador()
    print("\t GERANDO CENTRÓIDES INICIAIS ALEATÓRIOS USANDO LCG...")

    lista_numeros_aleatorios = get_random_list(random.randint(1, sys.maxsize),1664525, 1013904223, 2**32, NUMERO_CLUSTERS)
    
    lista_centroides_iniciais = []

    #obtem os centroides iniciais calculando aleatoriamente
    for i in range(NUMERO_CLUSTERS):

        indice = (lista_numeros_aleatorios[i] * (i+10)) % NUMERO_PONTOS
        ponto = lista_pontos[indice]

        while ponto in lista_centroides_iniciais:
            indice = get_random_num(random.randint(1, sys.maxsize),1664525, 1013904223, 2**32) % NUMERO_PONTOS
            ponto = lista_pontos[indice]

        lista_centroides_iniciais.append(ponto)
        print(f"Centróide número {i} sorteado : {ponto}")
    
    printa_separador()

    plota_pontos_centrodes(lista_pontos, lista_centroides_iniciais, "Centróides Iniciais")

    printa_separador()

    print("\t CALCULANDO MATRIZ DISTÂNCIA...")
    matriz_distancia = gera_matriz_distancia(lista_pontos, lista_centroides_iniciais)
    printa_matriz_distancia(matriz_distancia, lista_pontos, lista_centroides_iniciais)

    printa_separador()
    printa_separador()

    print("\t GERANDO CLUSTERS...")
    lista_clusters = define_clusters(matriz_distancia)
    printa_clusters(lista_clusters, lista_pontos, lista_centroides_iniciais)
    plota_pontos_clusters(lista_pontos, lista_centroides_iniciais, lista_clusters, "CLUSTERS INICIAIS")

    printa_separador()
    lista_centroides = atualiza_centroides(lista_pontos, lista_centroides_iniciais, lista_clusters)

    while (lista_centroides != lista_centroides_iniciais):
        printa_separador()
        print("\t ATUALIZANDO CENTROIDES...")
        plota_pontos_centrodes(lista_pontos, lista_centroides, "Novos Centróides")
        printa_separador()
        printa_separador()
        print("\t RECALCULANDO A MATRIZ DISTÂNCIA...")
        matriz_distancia = gera_matriz_distancia(lista_pontos, lista_centroides)
        printa_matriz_distancia(matriz_distancia, lista_pontos, lista_centroides)
        printa_separador()
        printa_separador()
        print("\t RECALCULANDO CLUSTERS...")
        lista_clusters = define_clusters(matriz_distancia)
        printa_clusters(lista_clusters, lista_pontos, lista_centroides)
        plota_pontos_clusters(lista_pontos, lista_centroides, lista_clusters, "Novos Clusters")
        printa_separador()
        printa_separador()
        print("\t RECALCULANDO CENTRÓIDES...")
        lista_centroides_iniciais = lista_centroides
        lista_centroides = atualiza_centroides(lista_pontos, lista_centroides, lista_clusters)
        
    
    printa_separador()
    print("\t DISPOSIÇÃO FINAL:")
    plota_pontos_clusters(lista_pontos, lista_centroides, lista_clusters, "K-MEAN FINAL")

main()