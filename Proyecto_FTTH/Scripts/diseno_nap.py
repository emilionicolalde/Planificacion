# Diseño de cajas NAP (opciones A y B) - se ejecuta dentro de QGIS.
# Distancias de acometida por la red vial (las acometidas van adosadas por los postes, Art. 9 ARCOTEL).
import math, heapq, pickle
from collections import defaultdict
import numpy as np
from qgis.core import *

OSM = ['/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Scripts/datos/osm/t%d.osm' % i for i in range(1, 5)]
BASE = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Capas/'
CUTOFF = 450.0
SKIP = {'footway', 'path', 'steps', 'corridor', 'cycleway', 'bridleway', 'construction', 'proposed', 'platform', 'track', 'rest_area'}

P = QgsProject.instance()
UTM = QgsCoordinateReferenceSystem('EPSG:32717'); WGS = QgsCoordinateReferenceSystem('EPSG:4326')
tu = QgsCoordinateTransform(WGS, UTM, P)

# ---------- grafo vial densificado ----------
def build_graph():
    nodes = {}; xy = []; adj = defaultdict(list)
    def nid(x, y):
        k = (round(x * 2), round(y * 2))
        if k not in nodes:
            nodes[k] = len(xy); xy.append((x, y))
        return nodes[k]
    seen = set()
    for f in OSM:
        L = QgsVectorLayer(f + '|layername=lines', 'x', 'ogr')
        for ft in L.getFeatures():
            h = ft['highway']
            if not h or h in SKIP or ft['osm_id'] in seen: continue
            seen.add(ft['osm_id'])
            g = QgsGeometry(ft.geometry()); g.transform(tu)
            g = g.densifyByDistance(10)
            pts = [QgsPointXY(v.x(), v.y()) for v in g.vertices()]
            for a, b in zip(pts[:-1], pts[1:]):
                i, j = nid(a.x(), a.y()), nid(b.x(), b.y())
                if i == j: continue
                d = math.hypot(a.x() - b.x(), a.y() - b.y())
                adj[i].append((j, d)); adj[j].append((i, d))
    return np.array(xy), adj

class Grid:
    def __init__(self, A, c=25):
        self.A = A; self.c = c; self.g = defaultdict(list)
        for i, (x, y) in enumerate(A): self.g[(int(x // c), int(y // c))].append(i)
    def nearest(self, x, y, rmax=200):
        best, bi = 1e18, -1; r = 0
        while r * self.c <= rmax + self.c:
            cx, cy = int(x // self.c), int(y // self.c)
            for dx in range(-r, r + 1):
                for dy in range(-r, r + 1):
                    if max(abs(dx), abs(dy)) != r: continue
                    for i in self.g.get((cx + dx, cy + dy), []):
                        d = (self.A[i, 0] - x) ** 2 + (self.A[i, 1] - y) ** 2
                        if d < best: best, bi = d, i
            if bi >= 0 and math.sqrt(best) <= r * self.c: break
            r += 1
        return bi, math.sqrt(best)

def preparar():
    xy, adj = build_graph()
    gN = Grid(xy, 25)
    pl = QgsVectorLayer(BASE + 'Base/Postes.shp', 'p', 'ogr')
    postes = []
    for f in pl.getFeatures():
        if f['en_calle'] != 1: continue
        p = tu.transform(f.geometry().asPoint())
        postes.append(dict(fid=f.id(), id=f['id'], cod=f['cod_cs'], x=p.x(), y=p.y(),
                           apto=(f['trafo'] == 0 and f['red_bt'] == 1)))
    PX = np.array([[p['x'], p['y']] for p in postes])
    # conectar postes al grafo
    base_n = len(xy)
    for k, p in enumerate(postes):
        n, d = gN.nearest(p['x'], p['y'])
        u = base_n + k
        adj[u].append((n, d)); adj[n].append((u, d))
    # Dijkstra desde cada poste (cutoff)
    dist = []
    for k in range(len(postes)):
        src = base_n + k; D = {src: 0.0}; out = {}; pq = [(0.0, src)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > D.get(u, 1e18): continue
            if u >= base_n: out[u - base_n] = d
            for v, w in adj[u]:
                nd = d + w
                if nd <= CUTOFF and nd < D.get(v, 1e18):
                    D[v] = nd; heapq.heappush(pq, (nd, v))
        dist.append(out)
    # domicilios -> poste en calle más cercano (último tramo)
    gP = Grid(PX, 25)
    dl = QgsVectorLayer(BASE + 'Base/Domicilios.shp', 'd', 'ogr')
    casas = []
    for f in dl.getFeatures():
        p = tu.transform(f.geometry().asPoint())
        k, d0 = gP.nearest(p.x(), p.y(), 400)
        casas.append((f.id(), k, d0))
    return postes, PX, dist, casas

def clusterizar(postes, PX, dist, casas, K, cap_factor=1.25, iters=15, seed=1):
    w = np.zeros(len(postes))
    for _, k, _ in casas: w[k] += 1
    dem = np.nonzero(w)[0]
    apt = np.array([i for i, p in enumerate(postes) if p['apto']])
    target = w.sum() / K; cap = math.ceil(target * cap_factor)
    # semilla: k-means ponderado (euclídeo) sobre postes con demanda
    rng = np.random.default_rng(seed)
    C = PX[rng.choice(dem, K, replace=False, p=w[dem] / w[dem].sum())].copy()
    for _ in range(25):
        lab = ((PX[dem, None, :] - C[None]) ** 2).sum(-1).argmin(1)
        for c in range(K):
            m = dem[lab == c]
            if len(m): C[c] = (PX[m] * w[m, None]).sum(0) / w[m].sum()
    centers = []
    used = set()
    for c in range(K):
        d = ((PX[apt] - C[c]) ** 2).sum(1); order = apt[np.argsort(d)]
        for o in order:
            if o not in used: centers.append(int(o)); used.add(int(o)); break
    for it in range(iters):
        # asignación con capacidad (greedy por distancia de red)
        pairs = []
        for i in dem:
            for ci, c in enumerate(centers):
                d = dist[c].get(int(i))
                if d is not None: pairs.append((d, int(i), ci))
        pairs.sort()
        load = np.zeros(K); asg = {}
        for d, i, ci in pairs:
            if i in asg or load[ci] + w[i] > cap: continue
            asg[i] = (ci, d); load[ci] += w[i]
        for i in dem:  # sin centro alcanzable con capacidad: el más cercano euclídeo
            i = int(i)
            if i not in asg:
                ci = int(((PX[centers] - PX[i]) ** 2).sum(1).argmin())
                d = dist[centers[ci]].get(i, math.hypot(*(PX[centers[ci]] - PX[i])) * 1.4)
                asg[i] = (ci, d); load[ci] += w[i]
        # actualizar medoides (postes aptos del grupo o cercanos)
        new = []
        for ci in range(K):
            mem = [i for i, (c, _) in asg.items() if c == ci]
            if not mem: new.append(centers[ci]); continue
            cand = set(int(x) for x in mem if postes[x]['apto']) | {centers[ci]}
            best, bc = 1e18, centers[ci]
            for c in cand:
                s = 0.0
                for i in mem:
                    d = dist[c].get(i)
                    s += w[i] * (d if d is not None else 1e5)
                if s < best: best, bc = s, c
            new.append(bc)
        if new == centers: break
        centers = new
    return centers, asg, w

def agrupar(PX, centers, size, pop_xy, iters=20):
    # agrupa NAPs en grupos de tamaño fijo (splitter primario / sector)
    pts = PX[centers]; n = len(centers); G = n // size
    rng = np.random.default_rng(0)
    C = pts[rng.choice(n, G, replace=False)].copy()
    for _ in range(iters):
        d = ((pts[:, None, :] - C[None]) ** 2).sum(-1)
        order = np.dstack(np.unravel_index(np.argsort(d, axis=None), d.shape))[0]
        lab = -np.ones(n, int); load = np.zeros(G, int)
        for i, g in order:
            if lab[i] < 0 and load[g] < size: lab[i] = g; load[g] += 1
        C = np.array([pts[lab == g].mean(0) for g in range(G)])
    # ordenar grupos por distancia al PoP -> número de puerto PON
    dpop = np.hypot(C[:, 0] - pop_xy[0], C[:, 1] - pop_xy[1])
    rank = {g: r + 1 for r, g in enumerate(np.argsort(dpop))}
    return np.array([rank[g] for g in lab]), C, rank
