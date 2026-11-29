# 05-nikel-laterit-open-pit

Open-pit nickel laterite (fictional Lamonto): drillholes, topography and block model.

Layered laterite profile, vertical holes. Blocks are 25 x 25 x 2 m so thin horizons are resolved.

![preview](../figures/preview-05-nikel-laterit-open-pit.png)

Left: plan view (collars, hole traces, samples). Middle: vertical section through the best slab. Right: one block-model bench.

## At a glance

| | |
|---|---|
| Holes | 155 (4,313.0 m drilled) |
| Assay intervals | 4,313 (4,313 with NI_PCT) |
| NI_PCT | mean 0.977, median 0.947, max 3.63 % Ni |
| Lithology intervals | 611 |
| Block model | 28,855 blocks |
| Topography | 2,193 grid points (+ DXF) |

## NI_PCT by lithology

| LITH | samples | mean | median | max |
|---|---|---|---|---|
| `SAP` | 1783 | 1.416 | 1.322 | 3.633 |
| `LIM` | 1175 | 1.059 | 1.032 | 2.002 |
| `OVB` | 193 | 0.624 | 0.61 | 1.169 |
| `BRK` | 1162 | 0.28 | 0.28 | 0.378 |

![stats](../figures/stats-05-nikel-laterit-open-pit.png)

## Block model by domain

| DOMAIN | blocks | Mt | mean grade |
|---|---|---|---|
| `BRK` | 8740 | 28.877 | 0.276 |
| `LIM` | 6091 | 11.18 | 0.908 |
| `OVB` | 2752 | 5.323 | 0.256 |
| `SAP` | 11272 | 23.331 | 1.227 |

Above a 1.0 % Ni cut-off: 9,475 blocks, 18.9 Mt at mean 1.41 % Ni (illustration only, not a resource estimate).

## Open it

- Notebook with every step: [`notebooks/05-nikel-laterit-open-pit.ipynb`](notebooks/05-nikel-laterit-open-pit.ipynb) ([Colab](https://colab.research.google.com/github/ghoziankarami/orebit-datasets/blob/main/docs/notebooks/05-nikel-laterit-open-pit.ipynb))
- Interactive 3D: [`3d/05-nikel-laterit-open-pit.html`](3d/05-nikel-laterit-open-pit.html) (download, open in a browser)
- Column dictionary and model notes: [`../05-nikel-laterit-open-pit/README.md`](../05-nikel-laterit-open-pit/README.md)
