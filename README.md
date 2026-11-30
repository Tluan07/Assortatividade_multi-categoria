# Multi-category and fuzzy assortativity

Python code for the similarity-based assortativity index r_sd for vertices with
multiple categories, and its fuzzy extension, used in:

- Linhares, Rêgo, Fierens. *Multi-Category Assortativity in Complex Networks*
  (crisp case, under review).
- Linhares, Rêgo, Fierens. *Fuzzy multi-category assortativity* (fuzzy case, under review).

Archived version: https://doi.org/10.5281/zenodo.24697331 (all versions).

## Files

| File | What it does |
| --- | --- |
| `assortatividade.py` | Main module: similarity functions and the index. The other scripts import it. |
| `deezer_analise.py` | Deezer friendship networks (Romania, Croatia, Hungary). |
| `coautoria_crisp_sem_peso.py` | Web of Science co-authorship networks, unweighted. |
| `coautoria_crisp_com_peso.py` | Same networks, weighted by collaboration recency. |
| `cocitacao_crisp.py` | Web of Science citation networks, crisp research-area attribute. |
| `cocitacao_fuzzy.py` | Same citation networks, fuzzy attribute (article length). |
| `camara_deputados.py` | Brazilian Chamber of Deputies co-authorship network, fuzzy voting-alignment attribute. |

(The file names use "cocitacao", but the networks are directed citation networks.)

## Requirements

- Python 3.10 or later
- TODO: list the libraries and versions here (see `requirements.txt`)

## How to run

Each script runs on its own from the main folder, for example:

```
python deezer_analise.py
```

TODO: say where to put the data files and which folder each script reads.

The expected value and the variance under the configuration model are estimated by
Monte Carlo with N = 10,000 draws. Random seed: TODO.

## Data

- **Deezer**: public, available at https://snap.stanford.edu/data/gemsec-Deezer.html
  (Rozemberczki et al., 2019).
- **Web of Science**: not redistributed here, because of the database license.
  Searches were done on 23 June 2026 in the Core Collection, Topic field, for
  "History of Probability" and "Cryptography", with no restriction on period,
  language or document type. Records were exported in plain text (tagged format).
  Co-authorship networks exclude papers with more than 25 authors.
- **Chamber of Deputies**: open data from https://dadosabertos.camara.leg.br,
  roll-call votes, government voting guidance and bill authorship, 2003 to 2025.

## How to cite

See `CITATION.cff` or use the DOI above.

## License

MIT
