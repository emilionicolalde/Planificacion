# Pipeline de ruteo (ejecutar en QGIS después de construir grafo_postes.pkl y naps_pop.pkl).
import pickle, math
import numpy as np
from collections import defaultdict, Counter
ns = {}; exec(open('/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Scripts/ruta_fibra.py').read(), ns)
S = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Scripts/datos/'
postes, XY, _adj0, info, comp, inter = pickle.load(open(S + 'grafo_postes.pkl', 'rb'))
naps, pop = pickle.load(open(S + 'naps_pop.pkl', 'rb'))
info = dict(info)

# enlaces de revisión para componentes aisladas
main = np.where(comp == 0)[0]
for c in sorted(set(comp) - {0}):
    m = np.where(comp == c)[0]
    D = np.sqrt(((XY[m][:, None, :] - XY[main][None]) ** 2).sum(-1)); a, b = np.unravel_index(D.argmin(), D.shape)
    i, j = int(m[a]), int(main[b]); info[(min(i, j), max(i, j))] = ('revision', float(D.min()))
# puentes
PUENTES = {}
for i, j, d, nombre, g in ns['puentes'](XY):
    e = (min(i, j), max(i, j))
    if e not in info or info[e][0] != 'vano':
        info[e] = ('puente', d); PUENTES[e] = (nombre, g.asWkt())
# PoP
POP = len(XY)
d = np.hypot(XY[:, 0] - pop[0], XY[:, 1] - pop[1]); jp = int(d.argmin())
info[(jp, POP)] = ('bajante_pop', float(d[jp]))
adj = ns['build_adj'](info)
tipo = lambda a, b: info[(min(a, b), max(a, b))]

# mufas de sector
Dpop, _ = ns['dijkstra'](adj, [POP])
sect = defaultdict(list)
for n in naps: sect[n['pon']].append(n)
fase_s = {p: l[0]['fase'] for p, l in sect.items()}
mufa = {}
for p, l in sect.items():
    Ds = [ns['dijkstra'](adj, [n['i']])[0] for n in l]
    cen = XY[[n['i'] for n in l]].mean(0)
    best = None
    for c in np.where(np.hypot(*(XY - cen).T) < 600)[0]:
        c = int(c)
        if postes[c]['trafo'] or any(c not in D for D in Ds): continue
        s = sum(D[c] for D in Ds) + 1.0 * Dpop.get(c, 1e9)
        if best is None or s < best[0]: best = (s, c)
    mufa[p] = best[1]

# troncal: Steiner desde el PoP
ALPHA = globals().get('ALPHA', 0.5)
tr_edges = ns['steiner'](adj, POP, set(mufa.values()), alpha=ALPHA)
par, order, nb = ns['arbol_hijos'](tr_edges, POP)
mufa_of = {c: p for p, c in mufa.items()}
down = defaultdict(list)
for u in reversed(order):
    if u in mufa_of: down[u].append(mufa_of[u])
    if par[u] is not None: down[par[u]] += down[u]
tr = {}
for u in order[1:]:
    e = (min(u, par[u]), max(u, par[u])); secs = down[u]
    need = 2 * len(secs); hilos = next(h for h in (12, 24, 48, 96, 144) if h >= need)
    tr[e] = dict(secs=sorted(secs), need=need, hilos=hilos, fase=min(fase_s[s] for s in secs), child=u)

# distribución: Steiner por sector, penalizando vanos ya cargados
load = Counter()
def extra(u, v, w):
    e = (min(u, v), max(u, v)); k = load[e] + (1 if e in tr else 0)
    return 0 if k < 1 else (0.5 * w if k == 1 else (3 * w if k == 2 else 20 * w))
ds = {}
for p in sorted(sect, key=lambda p: (fase_s[p], p)):
    E = ns['steiner'](adj, mufa[p], {n['i'] for n in sect[p]}, extra)
    ds[p] = E
    for e in E: load[e] += 1

RED = dict(info=info, POP=POP, mufa=mufa, tr=tr, ds=ds, fase_s=fase_s, sect=dict(sect), par=par, PUENTES=PUENTES, XY=XY, pop=pop, postes=postes)
pickle.dump(RED, open(S + 'red.pkl', 'wb'))

# ---------------- verificación de objetivos ----------------
def plen(es): return sum(info[e][1] for e in es)
used = set(tr) | {e for E in ds.values() for e in E}
ct = Counter(info[e][0] for e in used)
lens = np.array([info[e][1] for e in used if info[e][0] in ('vano', 'vano_largo', 'cruce_esquina', 'cruce_media', 'revision')])
cab = Counter()
for e in tr: cab[e] += 1
for E in ds.values():
    for e in E: cab[e] += 1
def path_up(u, pa):
    out = []
    while pa[u] is not None: out.append((min(u, pa[u]), max(u, pa[u]))); u = pa[u]
    return out
opt = []; ratio = []
for p, l in sect.items():
    m = mufa[p]; tp = path_up(m, par); Lt = plen(tp)
    ratio.append((round(Lt / max(1.0, Dpop[m]), 2), p, round(Lt)))
    runs = len({tr[e]['hilos'] for e in tp})
    pa, _, nbd = ns['arbol_hijos'](ds[p], m)
    for n in l:
        dp = path_up(n['i'], pa); Ld = plen(dp)
        branch = sum(1 for e in dp for x in e if len(nbd[x]) >= 3) // 2
        Ltot = (Lt + Ld) * 1.05 + n['acom']; spl = 2 + runs + 2 + branch + 1
        loss = Ltot / 1000 * 0.35 + 10.5 + 7.2 + 4 * 0.5 + spl * 0.1 + 3
        opt.append((round(loss, 2), n['cod'], round(Ltot), spl))
opt.sort(reverse=True)
OBJ = dict(
    tipos=dict(ct),
    pct_vano_50=round(float((lens <= 50).mean() * 100), 1), n_vano_largo=int(ct.get('vano_largo', 0)),
    cruces_media=int(ct.get('cruce_media', 0)), cruces_esquina=int(ct.get('cruce_esquina', 0)),
    cables=sorted(Counter(cab.values()).items()),
    peor_optico=opt[:3], mediana_optico=float(np.median([o[0] for o in opt])),
    troncal_km=round(plen(tr) / 1000, 2), troncal_f1_km=round(plen([e for e in tr if tr[e]['fase'] == 1]) / 1000, 2),
    dist_km=round(sum(plen(E) for E in ds.values()) / 1000, 2),
    dist_f1_km=round(sum(plen(E) for p, E in ds.items() if fase_s[p] == 1) / 1000, 2),
    hilos=dict(Counter(v['hilos'] for v in tr.values())), peor_rodeo=sorted(ratio, reverse=True)[:5],
    mufas_trafo=sum(postes[c]['trafo'] for c in mufa.values()))
for k, v in OBJ.items(): print(k, v)
