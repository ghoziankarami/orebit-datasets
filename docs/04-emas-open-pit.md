# 04-emas-open-pit

Open-pit gold (fictional Gunung Kencana): drillholes, topography and block model.

Steep stockwork with two grade shoots. Blocks are 15 x 15 x 10 m; topography is a ridge-and-valley surface.

![preview](../figures/preview-04-emas-open-pit.png)

Left: plan view (collars, hole traces, samples). Middle: vertical section through the best slab. Right: one block-model bench.

## At a glance

| | |
|---|---|
| Holes | 104 (19,160.8 m drilled) |
| Assay intervals | 12,669 (12,669 with AU_GPT) |
| AU_GPT | mean 0.494, median 0.033, max 14.5 g/t |
| Lithology intervals | 412 |
| Block model | 116,056 blocks |
| Topography | 3,481 grid points (+ DXF) |

## AU_GPT by lithology

| LITH | samples | mean | median | max |
|---|---|---|---|---|
| `OXIDE` | 2176 | 0.522 | 0.034 | 11.889 |
| `TRANS` | 1744 | 0.493 | 0.037 | 8.644 |
| `FRESH` | 8749 | 0.487 | 0.033 | 14.524 |

![stats](../figures/stats-04-emas-open-pit.png)

## Block model by domain

| DOMAIN | blocks | Mt | mean grade |
|---|---|---|---|
| `FRESH` | 82278 | 494.939 | 0.075 |
| `OXIDE` | 23630 | 113.861 | 0.062 |
| `TRANS` | 10148 | 55.706 | 0.106 |

Above a 0.5 g/t cut-off: 3,289 blocks, 18.9 Mt at mean 1.83 g/t (illustration only, not a resource estimate).

## Open it

- Notebook with every step: [`notebooks/04-emas-open-pit.ipynb`](notebooks/04-emas-open-pit.ipynb) ([Colab](https://colab.research.google.com/github/ghoziankarami/orebit-datasets/blob/main/docs/notebooks/04-emas-open-pit.ipynb))
- Interactive 3D: [`3d/04-emas-open-pit.html`](3d/04-emas-open-pit.html) (download, open in a browser)
- Column dictionary and model notes: [`../04-emas-open-pit/README.md`](../04-emas-open-pit/README.md)
