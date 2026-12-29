-- Queries for the Vaihingen water network database
.headers on
.mode column

-- 1. Demand and population per node, largest first
SELECT node_id, demand_cmh, pop FROM nodes WHERE type='J' ORDER BY demand_cmh DESC LIMIT 5;

-- 2. Total demand and residents (check: 190 m3/h, 20155)
SELECT ROUND(SUM(demand_cmh),2) AS total_demand_cmh, SUM(pop) AS residents FROM nodes;

-- 3. Pipe count and length per class
SELECT class, COUNT(*) AS n, ROUND(SUM(length_m),0) AS total_m FROM pipes GROUP BY class ORDER BY total_m DESC;

-- 4. Length per v2 diameter
SELECT dia_v2_mm, COUNT(*) AS n, ROUND(SUM(length_m),0) AS total_m FROM pipes GROUP BY dia_v2_mm ORDER BY dia_v2_mm;

-- 5. Pipes resized between v1 and v2
SELECT pipe_id, class, dia_v1_mm, dia_v2_mm FROM pipes WHERE dia_v1_mm<>dia_v2_mm ORDER BY class, pipe_id;

-- 6. Pipes with end-node elevations (JOIN twice)
SELECT p.pipe_id, a.elev_m AS from_elev, b.elev_m AS to_elev, ROUND(ABS(a.elev_m-b.elev_m),1) AS dz_m FROM pipes p JOIN nodes a ON a.node_id=p.from_node JOIN nodes b ON b.node_id=p.to_node ORDER BY dz_m DESC LIMIT 5;

-- 7. Dead ends: nodes used by exactly one pipe
SELECT node_id, COUNT(*) AS connections FROM (SELECT from_node AS node_id FROM pipes UNION ALL SELECT to_node FROM pipes) GROUP BY node_id HAVING COUNT(*)=1;

-- 8. Elevation range and the 35 m pressure window problem
SELECT MIN(elev_m) AS lowest, MAX(elev_m) AS highest, ROUND(MAX(elev_m)-MIN(elev_m),1) AS range_m FROM nodes WHERE type='J';

-- 9. Oldest water at 72 h, with population affected (JOIN)
SELECT w.node_id, w.age_h, n.pop FROM water_age w JOIN nodes n USING(node_id) ORDER BY w.age_h DESC LIMIT 5;

-- 10. Connections per node in a CTE, ranked
WITH deg AS (SELECT node_id, COUNT(*) AS k FROM (SELECT from_node AS node_id FROM pipes UNION ALL SELECT to_node FROM pipes) GROUP BY node_id) SELECT node_id, k, RANK() OVER (ORDER BY k DESC) AS rnk FROM deg ORDER BY k DESC LIMIT 5;

-- 11. Design iterations: pressure margin over 25 m
SELECT iteration, change, min_pressure_peak_m, ROUND(min_pressure_peak_m-25,2) AS margin_over_25m FROM design_iterations;

-- 12. Pipe length per resident, by class
SELECT class, ROUND(SUM(length_m)/(SELECT SUM(pop) FROM nodes),3) AS m_per_resident FROM pipes GROUP BY class;
