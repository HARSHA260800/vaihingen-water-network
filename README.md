```markdown
# Vaihingen drinking-water network: hydraulics, water age, PFAS scenarios, treatment sizing and SQL

Portfolio project for an entry-level role in drinking water supply and treatment.

A synthetic drinking-water distribution network for approximately 20,000 residents in Stuttgart-Vaihingen, including the Universität Stuttgart campus area. The project combines GIS-based demand allocation, hydraulic design, water-age analysis, hypothetical PFAS transport scenarios, conceptual treatment sizing and SQL analysis.

> **Important:** The network layout is synthetic and does not represent the actual Stuttgart drinking-water network. PFAS contamination is hypothetical. The model is not calibrated, pipes are straight lines between nodes, and supply is continuous. Treatment-sizing parameters are assumed values, not pilot-tested design data.

## Tools

- QGIS 3.44: network preparation, elevation sampling and population-based demand allocation.
- EPANET 2.2: hydraulics, water age and conservative-substance transport.
- Python/WNTR: model checks; check script in progress.
- SQLite: structured data storage and analysis.

## Data

| Dataset | Use |
|---|---|
| OpenStreetMap street grid and basemap | Network placement and mapping |
| LGL-BW DGM1, 1 m terrain model | Junction elevations |
| Zensus 2022, 100 m population grid | Residential demand allocation |

- OpenStreetMap attribution: © OpenStreetMap contributors.
- CRS: EPSG:25832 — ETRS89 / UTM zone 32N.
- Full dataset attribution and licence details will be included in the final report.

## Model summary

| Item | Value |
|---|---|
| Junctions / reservoir / pipes | 25 / 1 / 34 |
| Total pipe length | Approximately 14.2 km |
| Population design basis | Approximately 20,000 residents |
| Specific demand | 150 L per person per day, assumed |
| Average-day demand | 3,000 m³/day = 125 m³/h |
| Peak-day factor | 1.5, assumed |
| Theoretical peak-day demand | 4,500 m³/day = 187.5 m³/h |
| Rounded model base demand | 190 m³/h |
| Hourly demand pattern | Mean 1.0; peak 1.8; minimum 0.4 |
| Peak-hour flow | 342 m³/h at 07:00 |
| Minimum-hour flow | 76 m³/h |
| Head-loss method | Hazen–Williams, C = 130 |
| Source | Reservoir R1, fixed head 493 m |
| Junction elevation range | 431.4–466.2 m |
| Pressure targets | 25–60 m |
| Velocity target | 0.5–1.5 m/s |
| Head-loss target | Up to 5 m/km |

The model base demand is rounded from 187.5 to 190 m³/h. With a demand pattern averaging 1.0, the rounded model represents 4,560 m³/day rather than exactly 4,500 m³/day.

Hydraulic targets are project design criteria, not quoted regulatory limits.

## Network construction and demand allocation

The network was constructed on the public street grid. Pipes are straight connections between junctions, so their lengths are shorter than street-following routes. The model represents a simplified network of main and secondary pipes, not a construction-ready design.

Voronoi polygons were created around the junctions and clipped to the study area. Zensus residents were allocated to each polygon, and the total model demand was distributed proportionally:

`junction demand = 190 m³/h × allocated residents / total allocated residents`

Residential population is used as the demand proxy. Non-residential campus activity is not explicitly represented.

## Hydraulic design

The model was developed through reservoir-head adjustments and pipe resizing.

| Stage | Configuration |
|---|---|
| Initial model | Starting diameters; R1 head 501.2 m |
| First adjustment | R1 head reduced to 495 m |
| Diameter revision | Resized pipes; R1 head 495 m |
| Final model | Resized pipes; R1 head 493 m |

### Final findings

- All junctions meet the 25 m minimum pressure target at the 07:00 peak.
- Minimum peak pressure is approximately 25.7 m at J24.
- At 02:00, J16 is the only junction above the 60 m target, at approximately 61.3 m.
- A pressure-reducing arrangement for a low southern zone is proposed as an extension; it has not been modelled.

### Why a reservoir head of 493 m?

At 495 m with the resized pipes, night pressures reached approximately 63.34 m at J16 and 60.20 m at J21.

Reducing the head to 493 m brings J21 below 60 m and reduces J16 to approximately 61.3 m, while J24 retains approximately 25.7 m during the peak hour.

Lowering the head sufficiently to eliminate the remaining night-pressure exceedance would cause the minimum peak-pressure target to be missed.

For the current network configuration, the elevation range together with hydraulic losses creates a conflict between the peak minimum-pressure and night maximum-pressure targets.

## Water-age analysis

Water age was simulated for 240 h and evaluated over the final 24 h, after the daily cycle had stabilised.

| Junction | Maximum water age: peak-day scenario |
|---|---:|
| J1 | Approximately 14.1 h |
| J16 | Approximately 9.1 h |
| J18 | Approximately 8.8 h |
| J17 | Approximately 7.9 h |
| J3 | Approximately 7.5 h |

At average-day demand of approximately 125 m³/h, the maximum water age is approximately 18.5 h at J1.

An earlier 72 h run gave a maximum of 12.1 h at J1. The extended simulation replaced this result because the shorter run had not fully captured the stabilised daily cycle at that junction.

The physical dead ends are J18 and J22. The largest modelled water age occurs at J1, showing that the oldest water does not necessarily occur at a physical dead end.

Water age is used as a transport indicator. Microbiological safety and disinfectant residuals were not assessed.

## Hypothetical PFAS scenarios

PFAS was represented as a conservative substance without decay in the pipes. Simulations lasted 120 h with hourly reporting.

These scenarios do not describe actual contamination in Stuttgart-Vaihingen.

| Scenario | Set-up | Comparison value |
|---|---|---|
| A1 | Source concentration 0.15 µg/L, representing an assumed sum of 20 PFAS | 0.1 µg/L |
| A2 | Source concentration 0.08 µg/L, representing PFOA, PFOS, PFNA and PFHxS | 0.02 µg/L |
| B: recovery | Initial network concentration 0.15 µg/L; source changed to zero | Selected recovery thresholds |

The exact regulatory wording and application dates associated with these comparison values will be documented in the final report.

### Transport results

| Result | J8 | J20 | J1 |
|---|---:|---:|---:|
| A1/A2: first reported exceedance of the respective comparison value | Approximately 1 h | Approximately 5 h | Approximately 8 h |
| A1/A2: reported arrival at the full source concentration | Approximately 1 h | Approximately 5 h | Approximately 88 h |
| B: first reported concentration below both selected numerical thresholds | Approximately 1 h | Approximately 5 h | Approximately 8 h |

J1 shows a rapid initial concentration increase followed by a slow approach to the full source concentration. During recovery, a residual of approximately 0.007 µg/L persists until approximately 88 h.

Falling below a comparison threshold is therefore different from complete clearance.

An average-day comparison gives arrival times of approximately 1 h at J8, 6 h at J20 and 10 h at J1.

### Interpretation

A source-quality change can propagate through the modelled network within hours. The network should therefore not be treated as a protective barrier against a treatment-outlet contamination event.

These simulations describe distribution-system transport after an imposed source change. They do not predict breakthrough through treatment media.

## Conceptual PFAS treatment sizing

Treatment options were sized for a product-water flow of 190 m³/h. Media-life calculations use an average throughput of 3,000 m³/day.

Empty-bed contact time (EBCT), bed-volume capacity, bulk density, membrane flux and recovery are assumed design inputs.

| Option | Assumed basis | Calculated result |
|---|---|---|
| GAC, lead–lag | EBCT 10 min per stage | Approximately 31.7 m³ of media per stage |
| GAC vessel arrangement | Three parallel vessels per stage | Approximately 10.6 m³ per vessel |
| GAC vessel dimensions | Diameter 3 m; bed depth 1.5 m | Hydraulic loading approximately 9 m/h |
| GAC inventory | Bulk density 450 kg/m³ | Approximately 14.3 t per stage |
| Illustrative GAC life | 15,000 bed volumes | Approximately 158 days at 3,000 m³/day |
| Ion exchange | EBCT 3 min | Approximately 9.5 m³ of resin |
| Illustrative resin life | 40,000 bed volumes | Approximately 127 days at 3,000 m³/day |
| NF/RO | Recovery 80%; product flow 190 m³/h | Feed 237.5 m³/h; concentrate 47.5 m³/h |
| NF/RO membrane area | Product flux 20 L/(m²·h) | Approximately 9,500 m² |

These calculations demonstrate conceptual sizing, not validated media life or guaranteed PFAS removal.

Treatment sizing is separate from the distribution model. Storage and operating arrangements needed to bridge the 190 m³/h treatment flow and 342 m³/h network peak-hour demand were not sized.

A thesis-linked discussion of spent carbon, spent resin and thermal PFAS treatment will be added to the report.

## SQL component

Files in `sql/`:

- `schema.sql`
- `data.sql`
- `queries.sql`

Tables:

- `nodes`
- `pipes`
- `water_age`
- `design_iterations`

Twelve queries cover aggregation, joins, a common table expression and a window function.

Run from the repository root:

~~~bash
sqlite3 vaihingen.db < sql/schema.sql
sqlite3 vaihingen.db < sql/data.sql
sqlite3 vaihingen.db < sql/queries.sql
~~~

`sql/data.sql` contains both the first-version and resized second-version pipe diameters.

## Model files

| File | Description |
|---|---|
| `data/nodes.csv` | Junction data exported from QGIS |
| `data/pipes.csv` | Pipe data with first-version diameters |
| `data/pipes_v2.csv` | Resized diameters used in the final hydraulic model |
| `model/01_hydraulics_final.inp` | Final hydraulic model: v2 diameters, R1 head 493 m, CMH units, Hazen–Williams |
| `scripts/build_inp.py` | Builds the first-version EPANET input from the CSV exports |

Run the first-version build script from inside `data/`:

~~~bash
cd data
python ../scripts/build_inp.py
~~~

The script uses a starting head of 501.2 m and does not directly reproduce the final hydraulic design.

The backdrop path inside the final hydraulic input file refers to a local image that is not included.

## Reproducing the analyses

### Hydraulics

Open `model/01_hydraulics_final.inp` in EPANET 2.2 and run the analysis.

Reported pressure comparisons use:

- 07:00: peak demand.
- 02:00: night demand.

### Water age

The extended analysis uses:

- Quality parameter: Age.
- Simulation duration: 240 h.
- Evaluation period: final 24 h.
- Peak-day base demand: 190 m³/h.
- Average-day demand: approximately 125 m³/h.

### PFAS transport

The scenarios use:

- Conservative chemical transport.
- Simulation duration: 120 h.
- Reporting interval: 1 h.
- Scenario-specific source and initial concentrations.

Scenario model paths and exported result files will be documented alongside the final report. The hydraulic input file alone does not reproduce all water-age and PFAS scenarios.

## Limitations

- Synthetic, simplified network rather than the actual utility network.
- No calibration against measured pressure, flow or water-quality data.
- Straight-line pipe lengths rather than street-following routes.
- Residential population used as the demand proxy.
- Assumed demand pattern and pipe roughness.
- Continuous supply and a fixed-head source boundary.
- Hypothetical PFAS concentrations and source changes.
- Conservative transport without compound-specific pipe interactions.
- Assumed treatment capacities and media lives.
- No finite supply-storage design, fire-flow verification or disinfectant-residual analysis.

## Project status

| Component | Status |
|---|---|
| GIS data preparation and demand allocation | Completed |
| Hydraulic design iterations and final model | Completed |
| Extended water-age and average-day analysis | Completed and verified |
| PFAS scenarios A1, A2 and B | Completed and verified |
| Conceptual GAC, ion-exchange and NF/RO sizing | Calculations drafted using assumed parameters |
| SQL database and queries | Completed |
| WNTR check script | In progress |
| Project report | Pending |
| Maps and result figures | To be updated |
| Thesis-linked end-of-life discussion | To be completed |

Verification refers to checking simulation settings and results. It does not mean calibration or validation against field measurements.

## Standards and references

- DVGW W 400-1: planning reference.
- DVGW W 405: firefighting-water reference; fire-flow verification was not performed.
- German drinking-water regulation: PFAS comparison values; exact wording and application dates will be documented in the final report.

The stated hydraulic criteria are project targets, not quoted DVGW limits.

## Use of AI tools

I used an AI assistant for parts of this project, including explaining methods, drafting scripts and checking SQL.

The network design, modelling in EPANET and QGIS, design iterations and choice of the 493 m reservoir head are my own work.

## Author

Harsha Vardhan P G  
M.Sc. Water Resource Engineering and Management
```
