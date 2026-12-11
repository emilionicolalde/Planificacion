# p-mediana con capacidad sobre la red vial (alternancia asignación óptima / reubicación de medoides)
import math, pickle, sys
import numpy as np
import networkx as nx

DMAX = 150.0
PEN = 6.0          # penalización por metro de acometida sobre 150 m
UNREACH = 5000.0

postes, PX, dist, casas = pickle.load(open(sys.argv[1], 'rb'))
out_path = sys.argv[2]
w = np.zeros(len(postes), int)
for _, k, _ in casas: w[k] += 1
d0max = np.zeros(len(postes))  # tramo casa->poste más largo de cada poste
for _, k, d0 in casas: d0max[k] = max(d0max[k], d0)
dem = [int(i) for i in np.nonzero(w)[0]]
apt = [i for i, p in enumerate(postes) if p['apto']]
aptset = set(apt)

def cost(i, c):
    d = dist[c].get(i)
    if d is None: return UNREACH
    tot = d + d0max[i]
    return d + (PEN * (tot - DMAX) if tot > DMAX else 0.0)

def asignar(centers, cap):
    G = nx.DiGraph()
    total = int(w.sum())
    G.add_node('s', demand=-total); G.add_node('t', demand=total)
    for i in dem: G.add_edge('s', ('d', i), capacity=int(w[i]), weight=0)
    for ci, c in enumerate(centers):
        G.add_edge(('c', ci), 't', capacity=cap, weight=0)
    for i in dem:
        arcs = 0
        for ci, c in enumerate(centers):
            d = dist[c].get(i)
            if d is not None and d <= 400:
                G.add_edge(('d', i), ('c', ci), capacity=int(w[i]), weight=int(round(cost(i, c) * 10))); arcs += 1
        # desborde: al centro más cercano euclídeo, sin límite de capacidad y muy caro
        ci = int(((PX[centers] - PX[i]) ** 2).sum(1).argmin())
        G.add_edge(('d', i), ('o', ci), capacity=int(w[i]), weight=int(UNREACH * 10))
        G.add_edge(('o', ci), 't', weight=0)
    flow = nx.min_cost_flow(G)
    asg = {}  # i -> list of (ci, n)
    for i in dem:
        for (_, ci), f in flow[('d', i)].items():  # ('c',ci) u ('o',ci)
            if f > 0: asg.setdefault(i, []).append((ci, f))
    return asg

def objetivo(centers, asg):
    return sum(f * cost(i, centers[ci]) for i, l in asg.items() for ci, f in l)

def actualizar(centers, asg):
    K = len(centers); mem = [[] for _ in range(K)]
    for i, l in asg.items():
        for ci, f in l: mem[ci].append((i, f))
    new = []
    taken = set()
    for ci in range(K):
        m = mem[ci]
        if not m: new.append(centers[ci]); continue
        cand = {c for c in apt if dist[centers[ci]].get(c, 1e9) <= 120} | {centers[ci]}
        best, bc = 1e18, centers[ci]
        for c in cand:
            if c in taken: continue
            s = sum(f * cost(i, c) for i, f in m)
            if s < best: best, bc = s, c
        new.append(bc); taken.add(bc)
    return new

def semilla(K, seed):
    rng = np.random.default_rng(seed)
    p = w[dem] / w[dem].sum()
    C = PX[rng.choice(dem, K, replace=False, p=p)].astype(float)
    D = np.array(dem)
    for _ in range(30):
        lab = ((PX[D, None, :] - C[None]) ** 2).sum(-1).argmin(1)
        for c in range(K):
            mm = D[lab == c]
            if len(mm): C[c] = (PX[mm] * w[mm, None]).sum(0) / w[mm].sum()
    A = np.array(apt); centers = []; used = set()
    for c in range(K):
        for o in A[np.argsort(((PX[A] - C[c]) ** 2).sum(1))]:
            if int(o) not in used: centers.append(int(o)); used.add(int(o)); break
    return centers

def resolver(K, cap_factor, seeds=(1, 2, 3), iters=25):
    cap = math.ceil(w.sum() / K * cap_factor)
    best = None
    for s in seeds:
        centers = semilla(K, s)
        prev = None
        for it in range(iters):
            asg = asignar(centers, cap)
            obj = objetivo(centers, asg)
            new = actualizar(centers, asg)
            if new == centers or (prev is not None and obj >= prev - 1e-6): break
            centers, prev = new, obj
        asg = asignar(centers, cap); obj = objetivo(centers, asg)
        print(f'  K={K} semilla={s} obj={obj:.0f}', flush=True)
        if best is None or obj < best[0]: best = (obj, centers, asg, cap)
    return best

res = {}
for nombre, K in (('A', 128), ('B', 240)):
    obj, centers, asg, cap = resolver(K, 1.15)
    # métricas
    acom = []
    for idx, k, d0 in casas:
        l = asg[k]; ci = max(l, key=lambda t: t[1])[0]
        acom.append(d0 + dist[centers[ci]].get(k, float('nan')))
    acom = np.array(acom)
    load = np.zeros(K)
    for i, l in asg.items():
        for ci, f in l: load[ci] += f
    print(nombre, 'cap', cap, 'carga', load.min(), load.mean().round(1), load.max(),
          'acom p50/p90/p95/max', np.nanpercentile(acom, [50, 90, 95, 100]).round(0), '>150', int((acom > 150).sum()), 'nan', int(np.isnan(acom).sum()), flush=True)
    res[nombre] = dict(centers=centers, asg=asg, cap=cap)
pickle.dump(res, open(out_path, 'wb'))
