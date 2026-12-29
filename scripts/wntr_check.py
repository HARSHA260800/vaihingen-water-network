# Run from the repository root: python scripts/wntr_check.py
import wntr

wn = wntr.network.WaterNetworkModel('model/01_hydraulics_final.inp')
sim = wntr.sim.EpanetSimulator(wn)
results = sim.run_sim()

pressure = results.node['pressure']      # DataFrame: time x node
print(pressure.min().sort_values().head())   # lowest-pressure junctions
