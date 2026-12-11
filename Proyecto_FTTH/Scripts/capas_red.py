# Escribe en QGIS las capas de la red de fibra a partir de red.pkl (salida de rutear.py).
import pickle, math
from collections import defaultdict, Counter
import numpy as np
from qgis.core import *
from qgis.PyQt.QtGui import QColor

S = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Scripts/datos/'
OUT = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Capas/Diseno/'
R = pickle.load(open(S + 'red.pkl', 'rb'))
info, POP, mufa, tr, ds, fase_s, sect, par, PUENTES, XY, pop, postes = (R[k] for k in
    ('info', 'POP', 'mufa', 'tr', 'ds', 'fase_s', 'sect', 'par', 'PUENTES', 'XY', 'pop', 'postes'))
P = QgsProject.instance()
XYp = np.vstack([XY, [pop]])
def pt(i): return QgsPointXY(float(XYp[i, 0]), float(XYp[i, 1]))
def geom(e):
    a, b = e
    if e in PUENTES:
        g = QgsGeometry.fromWkt(PUENTES[e][1]); v = [QgsPointXY(p.x(), p.y()) for p in g.vertices()]
        if math.hypot(v[0].x() - XYp[a, 0], v[0].y() - XYp[a, 1]) > math.hypot(v[-1].x() - XYp[a, 0], v[-1].y() - XYp[a, 1]): v.reverse()
        return QgsGeometry.fromPolylineXY([pt(a)] + v + [pt(b)])
    return QgsGeometry.fromPolylineXY([pt(a), pt(b)])

# ---- tramos de cable troncal (corridas entre mangas/mufas) ----
nb = defaultdict(list)
for a, b in tr: nb[a].append(b); nb[b].append(a)
mufa_of = {c: p for p, c in mufa.items()}
corte = {u for u in nb if len(nb[u]) != 2 or u in mufa_of or u == POP}
run_id = {}; k = 0
for e in sorted(tr, key=lambda e: -tr[e]['need']):
    if e in run_id: continue
    k += 1; stack = [e]
    while stack:
        f = stack.pop()
        if f in run_id: continue
        run_id[f] = k
        for x in f:
            if x in corte: continue
            for y in nb[x]:
                g = (min(x, y), max(x, y))
                if g not in run_id and tr[g]['hilos'] == tr[f]['hilos']: stack.append(g)
mangas = [u for u in nb if len(nb[u]) >= 3 and u != POP and u not in mufa_of]

def capa(uri, nombre):
    return QgsVectorLayer(uri, nombre, 'memory')
L = capa('LineString?crs=EPSG:32717&field=tipo:string(12)&field=cable:string(12)&field=hilos:integer&field=fase:integer'
         '&field=vano:string(14)&field=long_m:double(8,1)&field=sectores:string(80)', 'Red_Fibra')
fs = []
for e, v in tr.items():
    f = QgsFeature(L.fields()); f.setGeometry(geom(e))
    f.setAttributes(['troncal', 'TR-%02d' % run_id[e], v['hilos'], v['fase'], info[e][0], round(info[e][1], 1),
                     ','.join('%02d' % s for s in v['secs'])[:80]])
    fs.append(f)
for p, E in ds.items():
    for e in E:
        f = QgsFeature(L.fields()); f.setGeometry(geom(e))
        f.setAttributes(['distribucion', 'DS-PON%02d' % p, 12, fase_s[p], info[e][0], round(info[e][1], 1), '%02d' % p])
        fs.append(f)
L.dataProvider().addFeatures(fs)

M = capa('Point?crs=EPSG:32717&field=codigo:string(12)&field=tipo:string(10)&field=pon:integer&field=fase:integer'
         '&field=poste_cs:string(20)&field=splitter:string(6)&field=naps:integer&field=hilos:integer', 'Mufas')
fs = []
for p, c in mufa.items():
    up = (min(c, par[c]), max(c, par[c])) if par.get(c) is not None else None
    f = QgsFeature(M.fields()); f.setGeometry(QgsGeometry.fromPointXY(pt(c)))
    f.setAttributes(['MUF-PON%02d' % p, 'sector', p, fase_s[p], postes[c]['cod'], '1:8', len(sect[p]), tr[up]['hilos'] if up else 0])
    fs.append(f)
for n, u in enumerate(sorted(mangas)):
    hs = max(tr[(min(u, x), max(u, x))]['hilos'] for x in nb[u])
    fz = min(tr[(min(u, x), max(u, x))]['fase'] for x in nb[u])
    f = QgsFeature(M.fields()); f.setGeometry(QgsGeometry.fromPointXY(pt(u)))
    f.setAttributes(['MG-%02d' % (n + 1), 'derivacion', 0, fz, postes[u]['cod'], '', 0, hs]); fs.append(f)
M.dataProvider().addFeatures(fs)

TXT = dict(vano_largo='Vano > 50 m: proyectar poste intermedio', cruce_media='Cruce aéreo a media cuadra: validar en campo',
           revision='Tramo fuera de corredor vial: verificar en campo', puente='Cruce por puente: permiso GAD y tubería metálica')
O = capa('Point?crs=EPSG:32717&field=tipo:string(12)&field=accion:string(60)&field=long_m:double(8,1)&field=uso:string(30)', 'Observaciones_Red')
fs = []; usados = defaultdict(set)
for e in tr: usados[e].add('troncal')
for p, E in ds.items():
    for e in E: usados[e].add('DS-PON%02d' % p)
for e, us in usados.items():
    t = info[e][0]
    if t in TXT:
        g = geom(e); f = QgsFeature(O.fields()); f.setGeometry(g.interpolate(g.length() / 2))
        f.setAttributes([t, TXT[t], round(info[e][1], 1), ','.join(sorted(us))[:30]]); fs.append(f)
O.dataProvider().addFeatures(fs)

# postes usados por la red propia
cab = Counter(); el = defaultdict(set)
for e, us in usados.items():
    for x in e:
        if x != POP: cab[x] = max(cab[x], len(us))
for c in mufa.values(): el[c].add('MUFA')
for u in mangas: el[u].add('MANGA')
for p, l in sect.items():
    for n in l: el[n['i']].add('NAP')
PR = capa('Point?crs=EPSG:32717&field=poste_cs:string(20)&field=cables:integer&field=elementos:string(20)&field=trafo:integer', 'Postes_Red')
fs = []
for x in sorted(set(cab) | set(el)):
    f = QgsFeature(PR.fields()); f.setGeometry(QgsGeometry.fromPointXY(pt(x)))
    f.setAttributes([postes[x]['cod'], cab[x], '+'.join(sorted(el[x])), postes[x]['trafo']]); fs.append(f)
PR.dataProvider().addFeatures(fs)

def escribir(layer, name):
    o = QgsVectorFileWriter.SaveVectorOptions(); o.driverName = 'ESRI Shapefile'; o.fileEncoding = 'UTF-8'
    for l in P.mapLayersByName(name): P.removeMapLayer(l)
    QgsVectorFileWriter.writeAsVectorFormatV3(layer, OUT + name + '.shp', P.transformContext(), o)
    return QgsVectorLayer(OUT + name + '.shp', name, 'ogr')

root = P.layerTreeRoot(); gdis = root.findGroup('Diseño de red')
old = gdis.findGroup('Red de fibra (Opción B)')
if old: gdis.removeChildNode(old)
grp = gdis.insertGroup(0, 'Red de fibra (Opción B)')
lay = {}
for layer, name in ((O, 'Observaciones_Red'), (M, 'Mufas'), (PR, 'Postes_Red'), (L, 'Red_Fibra')):
    lay[name] = escribir(layer, name)

# estilos
rf = lay['Red_Fibra']
def ls(color, w, dash=False):
    s = QgsLineSymbol.createSimple({'color': color, 'width': str(w), 'capstyle': 'round', 'line_style': 'dash' if dash else 'solid'}); return s
rules = QgsRuleBasedRenderer(QgsLineSymbol())
rt = rules.rootRule()
for expr, lab, sym in (
    ('"tipo"=\'troncal\' AND "hilos">=96', 'Troncal 96 hilos', ls('#b30000', 1.6)),
    ('"tipo"=\'troncal\' AND "hilos"=48', 'Troncal 48 hilos', ls('#e34a33', 1.25)),
    ('"tipo"=\'troncal\' AND "hilos"=24', 'Troncal 24 hilos', ls('#fc8d59', 1.0)),
    ('"tipo"=\'troncal\' AND "hilos"=12', 'Troncal 12 hilos', ls('#fdbb84', 0.8)),
    ('"tipo"=\'distribucion\' AND "fase"=1', 'Distribución 12 hilos – fase 1', ls('#2b8cbe', 0.45)),
    ('"tipo"=\'distribucion\' AND "fase"=2', 'Distribución 12 hilos – fase 2', ls('#7bccc4', 0.45, True))):
    r = QgsRuleBasedRenderer.Rule(sym, 0, 0, expr, lab); rt.appendChild(r)
rf.setRenderer(rules)
mm = lay['Mufas']
cats = [QgsRendererCategory('sector', QgsMarkerSymbol.createSimple({'name': 'diamond', 'color': '#ffd700', 'outline_color': 'black', 'size': '4'}), 'Mufa de sector (1:8)'),
        QgsRendererCategory('derivacion', QgsMarkerSymbol.createSimple({'name': 'circle', 'color': 'white', 'outline_color': '#b30000', 'size': '2.4'}), 'Manga de derivación troncal')]
mm.setRenderer(QgsCategorizedSymbolRenderer('tipo', cats))
pal = QgsPalLayerSettings(); pal.fieldName = 'codigo'; pal.enabled = True
tf = QgsTextFormat(); tf.setSize(7.5); b = QgsTextBufferSettings(); b.setEnabled(True); b.setSize(0.8); tf.setBuffer(b); pal.setFormat(tf)
mm.setLabeling(QgsVectorLayerSimpleLabeling(pal)); mm.setLabelsEnabled(True)
mm.setSubsetString('')
ob = lay['Observaciones_Red']
cats = []
for t, col, shape in (('vano_largo', '#ff00ff', 'triangle'), ('cruce_media', '#ff7f00', 'star'), ('revision', '#00ffff', 'square'), ('puente', '#00ff00', 'cross2')):
    cats.append(QgsRendererCategory(t, QgsMarkerSymbol.createSimple({'name': shape, 'color': col, 'outline_color': 'black', 'size': '3.6'}), TXT[t]))
ob.setRenderer(QgsCategorizedSymbolRenderer('tipo', cats))
pr = lay['Postes_Red']
pr.setRenderer(QgsSingleSymbolRenderer(QgsMarkerSymbol.createSimple({'name': 'circle', 'color': '#444444', 'size': '1.1', 'outline_style': 'no'})))
for name in ('Observaciones_Red', 'Mufas', 'Red_Fibra', 'Postes_Red'):
    P.addMapLayer(lay[name], False); grp.addLayer(lay[name])
grp.findLayer(lay['Postes_Red'].id()).setItemVisibilityChecked(False)
print('vanos', len(fs), 'mufas', len(mufa), 'mangas', len(mangas), 'cables troncal', k,
      'obs', Counter(f['tipo'] for f in ob.getFeatures()))
