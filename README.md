# Multi-category and fuzzy assortativity indices

Code for the similarity-based multi-category assortativity index (crisp and fuzzy versions),
with Monte Carlo estimation and delta-method 95% confidence intervals.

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

## Requirements

- Python 3.10 or newer
- `networkx` (all scripts)
- `pandas` and `openpyxl` (only `camara_deputados.py`)

Install: `python -m pip install -r requirements.txt`

## How to run

Run each script from the repository root, e.g. `python deezer_analise.py`. Data are downloaded automatically on the first run, into `./dados/`.

- Fixed settings in all scripts: random seed `42`, `N = 10,000` sampled pairs.
- Co-authorship scripts exclude papers with more than 25 authors.

## Data

- **Deezer**: SNAP GEMSEC Deezer dataset, https://snap.stanford.edu/data/gemsec_deezer_dataset.html (downloaded by `deezer_analise.py`).
- **Web of Science**: Core Collection, Topic field, searches "History of Probability" and "Cryptography", no restrictions, plain-text tagged export, performed on 23 June 2026. The exported files are provided in release v1.0 (`dados_hist_of_prob.zip`, `dados_cryptography.zip`) and downloaded by the scripts.
- **Chamber of Deputies**: Brazilian open data portal (2003-2025), packaged as `dados_camara.zip` in release v1.0.

## How to cite

See `CITATION.cff`.

## License

MIT
