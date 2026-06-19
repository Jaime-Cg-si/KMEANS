# K-Means do Zero 🧠

Implementação do algoritmo de clusterização **K-Means** em Python, construída
do zero e com o mínimo de bibliotecas prontas possível.

Este é um **projeto pessoal de estudo**, criado para entender a fundo como o
K-Means funciona por dentro — em vez de simplesmente chamar `.fit()` de uma
biblioteca pronta. Até os números aleatórios são gerados manualmente, por um
**Gerador Linear Congruente (LCG)** implementado no próprio projeto.

## O que está implementado

- **Gerador de aleatórios (LCG)** próprio, usado para:
  - gerar os pontos do dataset (com coordenadas no intervalo `[-10, 10]`);
  - sortear os centróides iniciais.
- **Distância euclidiana** entre pontos e centróides.
- **Matriz de distâncias** ponto × centróide.
- **Atribuição** de cada ponto ao cluster mais próximo.
- **Recálculo dos centróides** (centro de massa de cada cluster).
- **Laço de convergência**, que repete os passos até os centróides estabilizarem.
- **Visualização** com `matplotlib` (clusters coloridos e centróides destacados).

A única biblioteca externa usada é o `matplotlib`, exclusivamente para a parte
visual. Toda a lógica do algoritmo é feita "na mão".

## Requisitos

- Python 3
- matplotlib

Instalação da dependência:

```bash
pip install matplotlib
```

## Como rodar

```bash
python3 k_means.py
```

Ao executar, o programa:

1. gera os pontos aleatórios via LCG e mostra a dispersão inicial;
2. sorteia os centróides iniciais;
3. imprime a matriz de distâncias e os clusters a cada iteração;
4. abre as janelas do `matplotlib` mostrando a evolução dos clusters até a
   disposição final.

> As janelas do gráfico são **bloqueantes**: feche cada uma para o programa
> seguir para o próximo passo.

## Configuração

Os principais parâmetros ficam no topo do arquivo `k_means.py` e podem ser
alterados livremente:

| Constante         | O que controla                         | Valor padrão |
|-------------------|----------------------------------------|--------------|
| `NUMERO_PONTOS`   | quantidade de pontos do dataset        | `30`         |
| `NUMERO_CLUSTERS` | número de clusters (o "K" do K-Means)  | `3`          |

Você também pode ajustar o intervalo das coordenadas dos pontos dentro da
função `gera_pontos_aleatorios` (atualmente fixado em `[-10, 10]`).

> Dica: o `matplotlib` (via colormap `tab10`) distingue bem até **10 clusters**.
> Acima disso, as cores começam a se repetir.

## Como funciona (resumo)

O K-Means busca minimizar a variância dentro de cada cluster. A cada iteração:

1. cada ponto é atribuído ao centróide mais próximo;
2. cada centróide é recalculado como a média dos pontos do seu cluster.

Esse ciclo se repete até que os centróides parem de mudar (convergência).

---

Projeto desenvolvido para fins de estudo. Sinta-se à vontade para explorar,
modificar os parâmetros e experimentar. 🚀
