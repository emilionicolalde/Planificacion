# Ruteo de la red de fibra (troncal + distribución) poste a poste. Se ejecuta dentro de QGIS.
# Requiere: Postes.shp (en_calle, trafo), Cajas_NAP_OpcionB.shp (pon, fase, codigo), Nodo_PoP, OSM en Scripts/datos/osm.
import math, heapq, pickle
from collections import defaultdict
import numpy as np
from qgis.core import *

BASE = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/'
OSM = ['/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Scripts/datos/osm/t%d.osm' % i for i in range(1, 5)]
SKIP = {'footway', 'path', 'steps', 'corridor', 'cycleway', 'bridleway', 'construction', 'proposed', 'platform', 'track', 'rest_area', 'pedestrian'}
VANO_MAX = 50.0      # ARCOTEL zona urbana
VANO_FALLBACK = 90.0 # vanos largos permitidos solo como observación (poste intermedio)
CORR = 14.0          # corredor vial: distancia máx. de la línea del vano al eje de vía
CRUCE_MAX = 35.0
P = QgsProject.instance()
UTM = QgsCoordinateReferenceSystem('EPSG:32717'); WGS = QgsCoordinateReferenceSystem('EPSG:4326')
tu = QgsCoordinateTransform(WGS, UTM, P)

def to_utm(pt):
    return tu.transform(pt) if abs(pt.x()) < 1000 else pt

# ---------------- vías ----------------
def vias():
    segs = []; deg = defaultdict(int); seen = set()
    for f in OSM:
        L = QgsVectorLayer(f + '|layername=lines', 'x', 'ogr')
        for ft in L.getFeatures():
            h = ft['highway']
            if not h or h in SKIP or ft['osm_id'] in seen: continue
            seen.add(ft['osm_id'])
            g = QgsGeometry(ft.geometry()); g.transform(tu)
            pts = [QgsPointXY(v.x(), v.y()) for v in g.vertices()]
            for k, p in enumerate(pts):
                key = (round(p.x()), round(p.y()))
                deg[key] += 1 if k in (0, len(pts) - 1) else 2
            for a, b in zip(pts[:-1], pts[1:]):
                segs.append(QgsGeometry.fromPolylineXY([a, b]))
    inter = np.array([k for k, d in deg.items() if d >= 3], float)
    idx = QgsSpatialIndex()
    for i, g in enumerate(segs):
        f = QgsFeature(i); f.setGeometry(g); idx.addFeature(f)
    return segs, idx, inter

def dist_via(segs, idx, p, r=30):
    best = 1e9
    for i in idx.intersects(QgsRectangle(p.x() - r, p.y() - r, p.x() + r, p.y() + r)):
        best = min(best, segs[i].distance(QgsGeometry.fromPointXY(p)))
    return best

def cruza_via(segs, idx, g):
    for i in idx.intersects(g.boundingBox()):
        if segs[i].intersects(g): return True
    return False

# ---------------- grafo de postes ----------------
def grafo_postes(XY, segs, idx, inter):
    n = len(XY); adj = defaultdict(list); info = {}
    cell = defaultdict(list); C = 45
    for i, (x, y) in enumerate(XY): cell[(int(x // C), int(y // C))].append(i)
    def vecinos(i, r):
        x, y = XY[i]; out = []
        for dx in (-2, -1, 0, 1, 2):
            for dy in (-2, -1, 0, 1, 2):
                for j in cell.get((int(x // C) + dx, int(y // C) + dy), []):
                    if j > i:
                        d = math.hypot(XY[j, 0] - x, XY[j, 1] - y)
                        if d <= r: out.append((j, d))
        return out
    def near_inter(p):
        if len(inter) == 0: return 1e9
        return float(np.sqrt(((inter - [p.x(), p.y()]) ** 2).sum(1)).min())
    for i in range(n):
        for j, d in vecinos(i, VANO_FALLBACK):
            a = QgsPointXY(*XY[i]); b = QgsPointXY(*XY[j])
            samp = [QgsPointXY(a.x() + (b.x() - a.x()) * t, a.y() + (b.y() - a.y()) * t) for t in (0.25, 0.5, 0.75)]
            if any(dist_via(segs, idx, s) > CORR for s in samp): continue
            g = QgsGeometry.fromPolylineXY([a, b])
            if cruza_via(segs, idx, g):
                if d > CRUCE_MAX: continue
                esq = near_inter(samp[1]) <= 25
                tipo = 'cruce_esquina' if esq else 'cruce_media'
                cost = d + (20 if esq else 400)
            elif d <= VANO_MAX:
                tipo, cost = 'vano', d
            else:
                tipo, cost = 'vano_largo', d * 3
            adj[i].append((j, cost)); adj[j].append((i, cost)); info[(i, j)] = (tipo, d)
    return adj, info

def etipo(info, a, b):
    return info.get((a, b)) or info.get((b, a))

def dijkstra(adj, srcs, extra=None, init=None):
    D = {}; prev = {}; pq = []
    for s in srcs:
        d0 = init.get(s, 0.0) if init else 0.0
        D[s] = d0; prev[s] = None; pq.append((d0, s))
    heapq.heapify(pq)
    while pq:
        d, u = heapq.heappop(pq)
        if d > D.get(u, 1e18): continue
        for v, w in adj[u]:
            if extra: w = w + extra(u, v, w)
            nd = d + w
            if nd < D.get(v, 1e18): D[v] = nd; prev[v] = u; heapq.heappush(pq, (nd, v))
    return D, prev

def steiner(adj, root, terms, extra=None, alpha=0.0):
    # Takahashi-Matsuyama; alpha>0 penaliza colgar terminales de nodos profundos (limita rodeos desde la raíz)
    tree = {root}; edges = set(); pend = set(terms) - {root}; depth = {root: 0.0}
    while pend:
        D, prev = dijkstra(adj, tree, extra, {v: alpha * depth[v] for v in tree} if alpha else None)
        t = min(pend, key=lambda x: D.get(x, 1e18))
        if t not in D: raise RuntimeError('terminal inalcanzable %s' % t)
        path = [t]; u = t
        while u not in tree: u = prev[u]; path.append(u)
        path.reverse()  # desde el nodo del árbol hacia t
        w = {v: c for v, c in adj[path[0]]}
        for a, b in zip(path[:-1], path[1:]):
            c = min(c for v, c in adj[a] if v == b)
            depth[b] = depth[a] + c; edges.add((min(a, b), max(a, b))); tree.add(b)
        pend -= tree
    return edges

def arbol_hijos(edges, root):
    nb = defaultdict(list)
    for a, b in edges: nb[a].append(b); nb[b].append(a)
    par = {root: None}; order = [root]; st = [root]
    while st:
        u = st.pop()
        for v in nb[u]:
            if v not in par: par[v] = u; order.append(v); st.append(v)
    return par, order, nb

# ---------------- puentes (ARCOTEL Art. 4 num. 15: con autorización del GAD, en tubería lateral/inferior) ----------------
def puentes(XY, radio_pop=None, pop=None):
    out = []; seen = set()
    for f in OSM:
        L = QgsVectorLayer(f + '|layername=lines', 'x', 'ogr')
        for ft in L.getFeatures():
            ot = ft['other_tags'] or ''
            if not ft['highway'] or '"bridge"=>"yes"' not in ot or ft['osm_id'] in seen: continue
            seen.add(ft['osm_id'])
            g = QgsGeometry(ft.geometry()); g.transform(tu)
            if g.length() < 20: continue
            v = [QgsPointXY(p.x(), p.y()) for p in g.vertices()]
            A, B = np.array([v[0].x(), v[0].y()]), np.array([v[-1].x(), v[-1].y()])
            dA = np.hypot(*(XY - A).T); dB = np.hypot(*(XY - B).T)
            i, j = int(dA.argmin()), int(dB.argmin())
            if dA[i] > 60 or dB[j] > 60 or i == j: continue
            out.append((i, j, float(dA[i] + g.length() + dB[j]), ft['name'] or ft['highway'], g))
    return out

COSTO = dict(vano=lambda d: d, vano_largo=lambda d: 3 * d, cruce_esquina=lambda d: d + 45,
             cruce_media=lambda d: d + 400, revision=lambda d: 2 * d, bajante_pop=lambda d: d, puente=lambda d: d + 60)

def build_adj(info):
    adj = defaultdict(list)
    for (a, b), (t, d) in info.items():
        c = COSTO[t](d); adj[a].append((b, c)); adj[b].append((a, c))
    return adj
