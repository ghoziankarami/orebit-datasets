# Orebit Explain practice data

[Download the three exercises together](https://github.com/ghoziankarami/orebit-datasets/archive/df2c2149fcc9912f8c467415f282a8363f97e824.zip) or select the four CSVs in one row below. Use the files from the same folder together. Import collar, survey, assay and lithology into GeoSuite, then check hole counts, interval counts and grade units before estimating.

The place names identify lessons. The drillholes use synthetic local coordinates and do not represent observations, resources or reserves at those places. Do not overlay the drillholes on the regional map.

| Lesson | Grade | Holes | Assay intervals | Files |
|---|---|---:|---:|---|
| Pongkor | AU_GPT (g/t) | 103 | 11,526 | [collar](https://raw.githubusercontent.com/ghoziankarami/orebit-datasets/df2c2149fcc9912f8c467415f282a8363f97e824/01-emas-epitermal/collar.csv) · [survey](https://raw.githubusercontent.com/ghoziankarami/orebit-datasets/df2c2149fcc9912f8c467415f282a8363f97e824/01-emas-epitermal/survey.csv) · [assay](https://raw.githubusercontent.com/ghoziankarami/orebit-datasets/df2c2149fcc9912f8c467415f282a8363f97e824/01-emas-epitermal/assay.csv) · [litho](https://raw.githubusercontent.com/ghoziankarami/orebit-datasets/df2c2149fcc9912f8c467415f282a8363f97e824/01-emas-epitermal/litho.csv) |
| Pomalaa | NI_PCT (%) | 350 | 8,278 | [collar](https://raw.githubusercontent.com/ghoziankarami/orebit-datasets/df2c2149fcc9912f8c467415f282a8363f97e824/02-nikel-laterit/collar.csv) · [survey](https://raw.githubusercontent.com/ghoziankarami/orebit-datasets/df2c2149fcc9912f8c467415f282a8363f97e824/02-nikel-laterit/survey.csv) · [assay](https://raw.githubusercontent.com/ghoziankarami/orebit-datasets/df2c2149fcc9912f8c467415f282a8363f97e824/02-nikel-laterit/assay.csv) · [litho](https://raw.githubusercontent.com/ghoziankarami/orebit-datasets/df2c2149fcc9912f8c467415f282a8363f97e824/02-nikel-laterit/litho.csv) |
| Toboali | SN_KGM3 (kg/m³) | 500 | 5,990 | [collar](https://raw.githubusercontent.com/ghoziankarami/orebit-datasets/df2c2149fcc9912f8c467415f282a8363f97e824/03-timah-placer/collar.csv) · [survey](https://raw.githubusercontent.com/ghoziankarami/orebit-datasets/df2c2149fcc9912f8c467415f282a8363f97e824/03-timah-placer/survey.csv) · [assay](https://raw.githubusercontent.com/ghoziankarami/orebit-datasets/df2c2149fcc9912f8c467415f282a8363f97e824/03-timah-placer/assay.csv) · [litho](https://raw.githubusercontent.com/ghoziankarami/orebit-datasets/df2c2149fcc9912f8c467415f282a8363f97e824/03-timah-placer/litho.csv) |

## Reproduce the lesson

[Manifest](manifest.csv) lists row counts excluding headers and SHA-256 hashes for the original bytes at [revision df2c214](https://github.com/ghoziankarami/orebit-datasets/tree/df2c2149fcc9912f8c467415f282a8363f97e824). Compare the downloaded files before importing. The nickel geometry changed after this revision. Use this snapshot to reproduce the 8,278-interval exercise and the [current nickel dataset](../../02-nikel-laterit/) for updated teaching examples.

Credit Orebit.id, Orebit Synthetic Drillhole Datasets, [CC BY 4.0](../../LICENSE.txt). The linked CSVs are unchanged.
