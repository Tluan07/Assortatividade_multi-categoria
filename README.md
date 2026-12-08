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
`python metricas_redes.py deezer camara` for a subset of the metrics. The Deezer and Chamber of Deputies data are downloaded
automatically on the first run into `./dados/` and reused afterwards. The Web of Science
data are **not** distributed and must be placed in `./dados/` by the user (see
[Data availability](#data-availability)).

- Fixed settings in all scripts: random seed `42`, `N = 10,000` sampled pairs.
- Co-authorship scripts exclude papers with more than 25 authors.

## Data availability

| Dataset | Used by | Availability |
|---|---|---|
| Deezer Europe (SNAP) | `deezer_analise.py`, `metricas_redes.py` | Public. Downloaded automatically. |
| Chamber of Deputies | `camara_deputados.py`, `metricas_redes.py` | Public (open data). Downloaded automatically. |
| Web of Science | `coautoria_crisp_*.py`, `citacao_*.py`, `metricas_redes.py` | **Not redistributed** (licensed data). Must be collected by the user. |

### Web of Science (not included)

The bibliographic records come from the Web of Science Core Collection (Clarivate), obtained
under an institutional license. The license does not allow redistribution, so **the
records, and any file that reproduces them at record level, are not included in this
repository, its releases or its Zenodo archives**. Only the code is shared.

To reproduce the results you need your own access to the Web of Science Core Collection:

1. Run two independent searches in the **Topic** field, with the terms `History of Probability`
   and `Cryptography`, with no restriction on period, language or document type.
2. Export the results as **Plain text file** (tagged format) with the option
   *Full Record and Cited References*. Web of Science exports at most 1,000 records per file,
   so large results are split into several files.
3. Place the exported `.txt` files directly in these folders (the scripts create them on the
   first run):

   ```
   dados/
   |-- hist_of_prob/   <- exported files for "History of Probability"
   +-- cryptography/   <- exported files for "Cryptography"
   ```
4. Run the scripts as described above. If the files are missing, the scripts stop and print
   these instructions.

The searches used in the dissertation and papers were run on **23 June 2026**
(Cryptography: 54 files; History of Probability: 31 files). Because Web of Science is updated
continuously, repeating the searches later may return a slightly different set of records, so
results may differ marginally from the published ones. Tags read by the scripts: `AU`, `WC`,
`PY`, `DI`, `PG`, `CR`, `UT`.

**Requesting the data.** The exact files used can be requested from the authors, subject to
the permission of Clarivate. Please open an issue in this repository or contact the corresponding author.

### Deezer

SNAP GEMSEC Deezer dataset, https://snap.stanford.edu/data/gemsec_deezer_dataset.html
(downloaded by `deezer_analise.py`).

### Chamber of Deputies

Brazilian Chamber of Deputies open data portal (2003-2025), public. The files are packaged as
`dados_camara.zip` in release `v1.0`, from which `camara_deputados.py` downloads them. Keep that
asset available.

> **Note on earlier releases.** Releases before this change provided Web of Science files as
> release assets. They were removed because of the license restrictions described above.
> Versions of the scripts older than this change try to download them and will fail; use the
> latest version.

## How to cite

See `CITATION.cff`.

## License

MIT
