# Multi-category and fuzzy assortativity indices

Code for the similarity-based multi-category assortativity index (crisp and fuzzy versions),
with Monte Carlo estimation and delta-method 95% confidence intervals. It reproduces every
network result and every network-metrics table of the dissertation.

## Files

| File | Purpose |
|---|---|
| `assortatividade.py` | Core library: similarities (s_min, s_max, Jaccard, s_dir), moments, standard error, `calcular_r` |
| `deezer_analise.py` | Deezer networks (RO, HR, HU), 3 genre-granularity levels |
| `coautoria_crisp_sem_peso.py` | Co-authorship networks, unweighted (Web of Science) |
| `coautoria_crisp_com_peso.py` | Co-authorship networks, recency-weighted (Web of Science) |
| `citacao_crisp.py` | Directed citation networks, crisp (Web of Science) |
| `citacao_fuzzy.py` | Directed citation networks, fuzzy (Web of Science) |
| `camara_deputados.py` | Brazilian Chamber of Deputies, fuzzy Government/Opposition/Centrão |
| `metricas_redes.py` | Global network metrics (size, density, components, diameter, distances, clustering) |

## Which script produces which result

| Result | Scripts |
|---|---|
| Crisp article (Deezer, co-authorship, citation) | `deezer_analise.py`, `coautoria_crisp_sem_peso.py`, `coautoria_crisp_com_peso.py`, `citacao_crisp.py` |
| Fuzzy article (citation, Chamber of Deputies) | `citacao_fuzzy.py`, `camara_deputados.py` |
| Network-metrics tables | `metricas_redes.py` (`deezer`, `wos`, `fuzzy`, `camara`) |

All scripts use `assortatividade.py`.

## Requirements

- Python 3.10 or newer
- `networkx`, `numpy`, `scipy` (all scripts)
- `pandas` and `openpyxl` (only `camara_deputados.py` and `metricas_redes.py`)
- `python-calamine` (optional; makes reading the Chamber of Deputies `.xlsx` files much faster)

Install: `python -m pip install -r requirements.txt`

## How to run

Run each script from the repository root, e.g. `python deezer_analise.py`, or
`python metricas_redes.py deezer camara` for a subset of the metrics. Data are downloaded
automatically on the first run, into `./dados/`; later runs reuse the local files.

- Fixed settings in all scripts: random seed `42`, `N = 10,000` sampled pairs.
- Co-authorship scripts exclude papers with more than 25 authors.

## Data

- **Deezer**: SNAP GEMSEC Deezer dataset, https://snap.stanford.edu/data/gemsec_deezer_dataset.html (downloaded by `deezer_analise.py`).
- **Web of Science**: Core Collection, Topic field, searches "History of Probability" and "Cryptography", no restrictions, plain-text tagged export, performed on 23 June 2026. The exported files are provided in release `v1.0` (`dados_hist_of_prob.zip`, `dados_cryptography.zip`) and downloaded by the scripts.
- **Chamber of Deputies**: Brazilian open data portal (2003-2025), packaged as `dados_camara.zip` in release `v1.0`.

The data release `v1.0` must stay available: the scripts download from it.

## How to cite

See `CITATION.cff`.

## License

MIT
