PRAGMA foreign_keys=ON;
DROP TABLE IF EXISTS design_iterations;
DROP TABLE IF EXISTS water_age;
DROP TABLE IF EXISTS pipes;
DROP TABLE IF EXISTS nodes;
CREATE TABLE nodes(node_id TEXT PRIMARY KEY, type TEXT NOT NULL CHECK(type IN('J','R')), elev_m REAL, demand_cmh REAL, pop INTEGER, x REAL, y REAL);
CREATE TABLE pipes(pipe_id TEXT PRIMARY KEY, from_node TEXT NOT NULL REFERENCES nodes(node_id), to_node TEXT NOT NULL REFERENCES nodes(node_id), class TEXT, length_m REAL, dia_v1_mm INTEGER, dia_v2_mm INTEGER, c INTEGER DEFAULT 130);
CREATE TABLE water_age(node_id TEXT REFERENCES nodes(node_id), hour INTEGER, age_h REAL, PRIMARY KEY(node_id,hour));
CREATE TABLE design_iterations(iteration INTEGER PRIMARY KEY, change TEXT, head_m REAL, min_pressure_peak_m REAL, max_pressure_night_m REAL);
