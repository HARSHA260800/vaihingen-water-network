# Vaihingen drinking-water network: hydraulics, water age, PFAS scenarios and SQL

Portfolio project for an entry-level role in drinking water supply and treatment. Synthetic distribution network on the public street grid of Stuttgart-Vaihingen (about 20,000 residents).

**Important:** the network layout is synthetic (the real layout is not public), the PFAS source is a hypothetical scenario, the model is not calibrated, pipes are straight lines between nodes and supply is continuous.

## Tools
QGIS 3.44 (data preparation), EPANET 2.2 (hydraulics, water age, quality), Python/WNTR (checks), SQLite (data analysis).

## Data
- OpenStreetMap basemap (c) OpenStreetMap contributors
- LGL-BW DGM1 1 m terrain model (elevations)
- Zensus 2022 100 m population grid (demand allocation)
- CRS: EPSG:25832

## Model summary
| Item | Value |
|---|---|
| Junctions / pipes | 25 / 34 (14,162 m) |
| Demand | 150 L per person and day, peak-day factor 1.5, 190 m3/h |
| Head loss | Hazen-Williams, C = 130 |
| Source | Reservoir node R1, fixed head 493 m |
| Design targets | 25-60 m pressure, 0.5-1.5 m/s (project targets, not quoted limits) |

## Key findings
- One pressure zone cannot meet the 25-60 m window: the elevation range is 34.8 m, plus 1-2 m of peak head loss. J16 exceeds 60 m at night by about 1.3 m. A PRV for the low south zone is an option.
- Maximum water age is 12.1 h at J1 (EPANET). The dead ends are J18 and J22.

## Why a head of 493 m
I set the reservoir head to 493 m so that night pressures (02:00) come down while the 07:00 peak still meets the 25 m minimum. At 495 m, J16 reached 63.3 m and J21 60.2 m at night. At 493 m only J16 remains above 60 m (about 61.3 m), and the lowest peak pressure is J24 at about 25.7 m. Lowering the head further would push J24 below 25 m, so 493 m is the compromise a single pressure zone allows.

## Model files
- `data/nodes.csv`, `data/pipes.csv`: QGIS exports (pipes.csv holds the first-version diameters).
- `data/pipes_v2.csv`: resized diameters used in the final model.
- `model/01_hydraulics_final.inp`: final EPANET 2.2 input file (v2 diameters, R1 head 493 m, units CMH, Hazen-Williams). The backdrop path inside the file points to a local image that is not included.
- `scripts/build_inp.py`: builds the first-version EPANET file from the CSVs (starting head: highest junction + 35 m = 501.2 m). Run it from inside `data/`: `cd data && python ../scripts/build_inp.py`.

## Reproducing the results
Open `model/01_hydraulics_final.inp` in EPANET 2.2 (File > Import > Network) and run the analysis. Pressures were read at 07:00 (peak) and 02:00 (night). The water age results come from a separate 72 h run with the quality parameter set to Age.

## SQL part
Files in `sql/`: `schema.sql`, `data.sql`, `queries.sql`. Tables: nodes, pipes, water_age, design_iterations. 12 queries covering aggregation, joins, a CTE and a window function.

```
sqlite3 vaihingen.db < sql/schema.sql
sqlite3 vaihingen.db < sql/data.sql
sqlite3 vaihingen.db < sql/queries.sql
```

`sql/data.sql` contains both the first-version and the resized second-version diameters.

## Status
- Done: data preparation, hydraulic design iterations, water age, SQL database, EPANET model files.
- In progress: PFAS scenarios (A1, A2, B), treatment sizing (GAC, ion exchange, NF/RO), project report, WNTR check script.

## Standards
DVGW W 400-1 (planning) and W 405 (firefighting water) used as references. Design pressures are project targets, not quoted limits.

## Use of AI tools
I used an AI assistant for parts of this project, such as explaining methods, drafting scripts and checking my SQL. The network design, the modelling in EPANET and QGIS, the design iterations and the choice of the 493 m head are my own work.

## Author
Harsha Vardhan P G, M.Sc. Water Resource Engineering and Management.
