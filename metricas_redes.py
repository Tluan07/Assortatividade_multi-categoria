# -*- coding: utf-8 -*-
"""
metricas_redes.py -- métricas globais (tamanho, densidade, componentes,
diâmetro, distância média e agrupamento) das redes da dissertação.

Uso (na pasta do repositório; os dados são baixados na primeira execução):

    python metricas_redes.py                 # todas as redes
    python metricas_redes.py deezer camara   # só algumas: deezer wos fuzzy camara

Saída: metricas_redes.csv e metricas_redes.tex.
Convenções: todas as métricas são calculadas no grafo NÃO direcionado.
Diâmetro e distância média usam só a maior componente conexa. O diâmetro é
exato; a distância média é estimada com 1.000 vértices de origem sorteados
(semente 1), por isso pode variar na segunda casa decimal.
"""
import csv, os, random, sys
import numpy as np
import networkx as nx
import pandas as pd
from scipy.sparse.csgraph import shortest_path

try:                                   # leitura bem mais rápida dos .xlsx da Câmara
    import python_calamine             # noqa: F401
    _read_excel = pd.read_excel
    pd.read_excel = lambda f, **k: _read_excel(f, engine='calamine', **k)
except ImportError:
    pass

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
os.chdir(AQUI)

CAMPOS = ['vertices', 'arestas', 'densidade', 'grau_medio', 'componentes',
          'maior_comp_pct', 'diametro', 'dist_media', 'agrup_global', 'agrup_medio']


def metricas(G):
    G = nx.Graph(G)                                   # ignora o sentido das arestas
    n, m = G.number_of_nodes(), G.number_of_edges()
    comps = sorted(nx.connected_components(G), key=len, reverse=True)
    H = nx.convert_node_labels_to_integers(G.subgraph(comps[0]))
    random.seed(1)
    src = random.sample(range(H.number_of_nodes()), min(1000, H.number_of_nodes()))
    d = shortest_path(nx.to_scipy_sparse_array(H, format='csr'), method='D',
                      unweighted=True, indices=src)
    return dict(vertices=n, arestas=m, densidade=nx.density(G), grau_medio=2 * m / n,
                componentes=len(comps), maior_comp_pct=100 * len(comps[0]) / n,
                diametro=nx.diameter(H, usebounds=True),
                dist_media=float(d[np.isfinite(d) & (d > 0)].mean()),
                agrup_global=nx.transitivity(G), agrup_medio=nx.average_clustering(G))


def redes_deezer():
    import deezer_analise as de
    de.baixar_dados_deezer(de.DATA_DIR)
    for pais in de.PAISES:
        G, _ = de.construir_rede(pais, de.DATA_DIR)
        yield 'Deezer', pais, G


def redes_wos():
    import coautoria_crisp_sem_peso as co
    import citacao_crisp as ci
    ci.garantir_dados()
    for nome, pasta in co.TOPICOS.items():
        yield 'Coautoria', nome, co.construir_rede(co.ler_pasta(pasta))[0]
    for nome, pasta in ci.TOPICOS.items():
        yield 'Citação (crisp)', nome, ci.construir_rede(ci.ler_pasta(pasta))[0]


def redes_fuzzy():
    import citacao_fuzzy as cf
    cf.garantir_dados()
    for nome, pasta in cf.TOPICOS.items():
        yield 'Citação (fuzzy)', nome, cf.construir_rede(cf.ler_pasta(pasta))[0]


def redes_camara():
    import camara_deputados as cd
    cd.baixar_e_extrair_dados()
    pasta = cd.PASTA
    if not os.path.exists(os.path.join(pasta, 'proposicoesAutores-2003.xlsx')):
        for raiz, _, arqs in os.walk(pasta):           # zip extraído com subpasta
            if 'proposicoesAutores-2003.xlsx' in arqs:
                pasta = raiz
                break
    limiares, cache, _ = cd.calcular_limiares_globais(pasta, cd.MANDATOS)
    todos = sorted({a for anos in cd.MANDATOS.values() for a in anos})
    max_autores = cd.calcular_max_autores_global(pasta, todos)
    for rotulo, anos in cd.MANDATOS.items():
        pf, pc = cache[rotulo]
        attrs = {d: cd.pertinencias_eixo_unico(pf[d] - pc.get(d, 0.0), limiares) for d in pf}
        yield 'Câmara', rotulo, cd.construir_rede(pasta, anos, attrs, max_autores)[0]


GRUPOS = {'deezer': redes_deezer, 'wos': redes_wos, 'fuzzy': redes_fuzzy, 'camara': redes_camara}
LINHAS = [('Vértices', 'vertices', 0), ('Arestas', 'arestas', 0), ('Grau médio', 'grau_medio', 2),
          ('Densidade', 'densidade', 5), ('Componentes conexas', 'componentes', 0),
          ('Maior componente (\\% dos vértices)', 'maior_comp_pct', 1), ('Diâmetro', 'diametro', 0),
          ('Distância média', 'dist_media', 2), ('Agrupamento global', 'agrup_global', 4),
          ('Agrupamento médio', 'agrup_medio', 4)]


def br(x, casas):                                     # número no formato pt-BR para o LaTeX
    s = f"{x:,.{casas}f}"
    return s.replace(',', 'X').replace('.', '{,}').replace('X', '.') if casas else s.replace(',', '.')


def tabela_tex(grupo, cols):
    t = ["\\begin{table}[ht]", "\\centering", f"\\caption{{Métricas globais das redes ({grupo}).}}",
         "\\small", "\\begin{tabular}{l" + "r" * len(cols) + "}", "\\toprule",
         " & " + " & ".join(rot for rot in cols) + " \\\\", "\\midrule"]
    for rot, k, c in LINHAS:
        t.append(rot + " & " + " & ".join(br(v[k], c) for v in cols.values()) + " \\\\")
    return "\n".join(t + ["\\bottomrule", "\\end{tabular}", "\\end{table}"])


def main(escolhas):
    escolhas = [e for e in escolhas if e in GRUPOS] or list(GRUPOS)
    linhas_csv, tex = [], []
    for g in escolhas:
        cols = {}
        for rede, nome, G in GRUPOS[g]():
            print(f"{rede} / {nome} ...", flush=True)
            cols[f"{rede} {nome}"] = m = metricas(G)
            linhas_csv.append([g, rede, nome] + [m[k] for k in CAMPOS])
            print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in m.items()}, flush=True)
        tex.append(tabela_tex(g, cols))
    with open('metricas_redes.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['grupo', 'rede', 'nome'] + CAMPOS)
        w.writerows(linhas_csv)
    open('metricas_redes.tex', 'w', encoding='utf-8').write("\n\n".join(tex) + "\n")
    print("\nArquivos gerados: metricas_redes.csv e metricas_redes.tex")


if __name__ == '__main__':
    main(sys.argv[1:])
