"""Build an EPANET 2.2 input file (town_v1.inp) from nodes.csv and pipes.csv.

Put this file in the same folder as nodes.csv and pipes.csv and run:
    python build_inp.py
nodes.csv columns : node_id, type (J or R), elev, demand_cmh, x, y
pipes.csv columns : pipe_id, from_node, to_node, class, length_m, dia_mm, c
Units: flow m3/h (CMH), length/elevation/head in m, diameter in mm, Hazen-Williams.
"""
import csv
import sys

HEAD_ABOVE_MAX = 35.0   # m above the highest junction: starting value for the reservoir head
PATTERN = [0.5, 0.4, 0.4, 0.4, 0.5, 0.9, 1.5, 1.8, 1.6, 1.3, 1.2, 1.1,
           1.1, 1.0, 0.9, 0.9, 1.0, 1.3, 1.6, 1.5, 1.1, 0.8, 0.6, 0.6]


def rows(name):
    try:
        with open(name, newline='', encoding='utf-8-sig') as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        sys.exit('File not found: ' + name + ' (put it next to this script)')


def num(row, key, who):
    raw = (row.get(key) or '').strip().replace(',', '.')
    if raw == '' or raw.upper() == 'NULL':
        sys.exit('Missing value: ' + who + ' has no ' + key)
    try:
        return float(raw)
    except ValueError:
        sys.exit('Not a number: ' + who + ' ' + key + ' = ' + raw)


def text(row, key, who):
    raw = (row.get(key) or '').strip()
    if raw == '' or raw.upper() == 'NULL':
        sys.exit('Missing value: ' + who + ' has no ' + key)
    return raw


nodes = rows('nodes.csv')
pipes = rows('pipes.csv')

ids = []
for n in nodes:
    ids.append(text(n, 'node_id', 'a node'))
if len(set(ids)) != len(ids):
    sys.exit('Duplicate node_id values in nodes.csv')
idset = set(ids)

junc, res = [], []
for n in nodes:
    t = text(n, 'type', n['node_id']).upper()
    (junc if t == 'J' else res).append(n)
if len(res) != 1:
    sys.exit('Expected exactly one reservoir (type R), found %d' % len(res))

used = set()
for p in pipes:
    who = 'pipe ' + (p.get('pipe_id') or '?')
    a = text(p, 'from_node', who)
    b = text(p, 'to_node', who)
    if a not in idset or b not in idset:
        sys.exit(who + ' refers to an unknown node: ' + a + ' / ' + b)
    used.update([a, b])
unused = idset - used
if unused:
    print('WARNING: nodes with no pipe:', ', '.join(sorted(unused)))

elevs = [num(n, 'elev', n['node_id']) for n in junc]
demand = [num(n, 'demand_cmh', n['node_id']) for n in junc]
head = max(elevs) + HEAD_ABOVE_MAX
print('Junctions: %d, pipes: %d' % (len(junc), len(pipes)))
print('Total demand (m3/h): %.2f' % sum(demand))
print('Junction elevation: min %.1f m, max %.1f m, range %.1f m' % (min(elevs), max(elevs), max(elevs) - min(elevs)))
print('Reservoir head (m): %.1f (starting value, tune in EPANET)' % head)

L = ['[TITLE]', 'Vaihingen PFAS portfolio (synthetic network)', '']
L += ['[JUNCTIONS]', ';ID\tElev\tDemand\tPattern']
for n, e, d in zip(junc, elevs, demand):
    L.append('%s\t%.1f\t%.3f\tDAILY' % (n['node_id'].strip(), e, d))
L += ['', '[RESERVOIRS]', ';ID\tHead']
for n in res:
    L.append('%s\t%.1f' % (n['node_id'].strip(), head))
L += ['', '[PIPES]', ';ID\tNode1\tNode2\tLength\tDiameter\tRoughness\tMinorLoss\tStatus']
for p in pipes:
    who = 'pipe ' + p['pipe_id']
    L.append('%s\t%s\t%s\t%.1f\t%d\t%d\t0\tOpen' % (
        p['pipe_id'].strip(), p['from_node'].strip(), p['to_node'].strip(),
        num(p, 'length_m', who), int(num(p, 'dia_mm', who)), int(num(p, 'c', who))))
L += ['', '[PATTERNS]', ';ID\tMultipliers']
for i in range(0, 24, 6):
    L.append('DAILY\t' + ' '.join(str(v) for v in PATTERN[i:i + 6]))
L += ['', '[COORDINATES]', ';Node\tX\tY']
for n in nodes:
    who = n['node_id']
    L.append('%s\t%.1f\t%.1f' % (who.strip(), num(n, 'x', who), num(n, 'y', who)))
L += ['', '[OPTIONS]', 'Units\tCMH', 'Headloss\tH-W', 'Quality\tNone', 'Pattern\tDAILY', '',
      '[TIMES]', 'Duration\t24:00', 'Hydraulic Timestep\t1:00', 'Quality Timestep\t0:05',
      'Pattern Timestep\t1:00', 'Report Timestep\t1:00', '', '[END]']

with open('town_v1.inp', 'w') as f:
    f.write('\n'.join(L) + '\n')
print('Wrote town_v1.inp')
