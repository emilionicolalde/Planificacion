# Crea en QGIS las capas de las opciones A y B a partir de prep.pkl y res2.pkl
import pickle, math, random
import numpy as np
from qgis.core import *
from qgis.PyQt.QtCore import QMetaType
from qgis.PyQt.QtGui import QColor

S = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Scripts/datos/'
OUT = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Capas/Diseno/'
postes, PX, dist, casas = pickle.load(open(S + 'prep.pkl', 'rb'))
res = pickle.load(open(S + 'res2.pkl', 'rb'))
P = QgsProject.instance()
UTM = QgsCoordinateReferenceSystem('EPSG:32717'); WGS = QgsCoordinateReferenceSystem('EPSG:4326')
tu = QgsCoordinateTransform(WGS, UTM, P)
pop = next(P.mapLayersByName('Nodo_PoP')[0].getFeatures()).geometry().asPoint()
pop = tu.transform(pop) if abs(pop.x()) < 1000 else pop
dl = QgsVectorLayer(OUT + '../Base/Domicilios.shp', 'd', 'ogr')
casa_xy = {f.id(): tu.transform(f.geometry().asPoint()) for f in dl.getFeatures()}

OPC = {
    'A': dict(K=128, G=32, nombre='Opción A — 128 NAP (~59 viv/NAP)', split1='1:4', split2='1:8', puertos=8),
    'B': dict(K=240, G=32, nombre='Opción B — 240 NAP (~32 viv/NAP)', split1='1:8', split2='1:4', puertos=4),
}

def agrupar(pts, G, iters=30):
    n = len(pts); cap = math.ceil(n / G)
    rng = np.random.default_rng(0)
    C = pts[rng.choice(n, G, replace=False)].astype(float)
    for _ in range(iters):
        d = ((pts[:, None, :] - C[None]) ** 2).sum(-1)
        flat = np.argsort(d, axis=None)
        lab = -np.ones(n, int); load = np.zeros(G, int)
        for f in flat:
            i, g = divmod(int(f), G)
            if lab[i] < 0 and load[g] < cap: lab[i] = g; load[g] += 1
        C = np.array([pts[lab == g].mean(0) for g in range(G)])
    ang = np.arctan2(C[:, 1] - pop.y(), C[:, 0] - pop.x())
    dpop = np.hypot(C[:, 0] - pop.x(), C[:, 1] - pop.y())
    # numeración: por anillos de distancia y, dentro, en sentido horario desde el norte
    orden = sorted(range(G), key=lambda g: (int(dpop[g] // 350), -((ang[g] - math.pi / 2) % (2 * math.pi))))
    rank = {g: r + 1 for r, g in enumerate(orden)}
    return np.array([rank[g] for g in lab])

def escribir(layer, path):
    o = QgsVectorFileWriter.SaveVectorOptions(); o.driverName = 'ESRI Shapefile'; o.fileEncoding = 'UTF-8'
    QgsVectorFileWriter.writeAsVectorFormatV3(layer, path, P.transformContext(), o)

resumen = {}
root = P.layerTreeRoot()
gdis = root.findGroup('Diseño de red')
for op, cfg in OPC.items():
    centers = res[op]['centers']; asg = res[op]['asg']; K = cfg['K']
    pon = agrupar(PX[centers], cfg['G'])
    # número de NAP dentro de cada PON, por cercanía al PoP
    nap_n = {}
    for g in set(pon):
        idx = [ci for ci in range(K) if pon[ci] == g]
        idx.sort(key=lambda ci: math.hypot(PX[centers[ci], 0] - pop.x(), PX[centers[ci], 1] - pop.y()))
        for r, ci in enumerate(idx): nap_n[ci] = r + 1
    cod = {ci: f'PON{pon[ci]:02d}-N{nap_n[ci]}' for ci in range(K)}
    # repartir las casas de cada poste según el flujo
    cola = {i: [ci for ci, f in l for _ in range(f)] for i, l in asg.items()}
    filas = []
    for fid, k, d0 in sorted(casas, key=lambda c: c[2]):
        ci = cola[k].pop(0); c = centers[ci]
        dr = dist[c].get(k)
        dr = dr if dr is not None else math.hypot(*(PX[c] - PX[k])) * 1.4
        filas.append((fid, ci, d0 + dr))
    # capa de asignación (líneas casa -> NAP)
    la = QgsVectorLayer('LineString?crs=EPSG:32717&field=dom_id:integer&field=nap:string(14)&field=pon:integer&field=dist_m:double(8,1)&field=sobre150:integer', 'a', 'memory')
    feats = []; stats = {ci: [] for ci in range(K)}
    for fid, ci, d in filas:
        f = QgsFeature(la.fields())
        p = casa_xy[fid]; q = QgsPointXY(*PX[centers[ci]])
        f.setGeometry(QgsGeometry.fromPolylineXY([p, q]))
        f.setAttributes([fid, cod[ci], int(pon[ci]), round(d, 1), int(d > 150)])
        feats.append(f); stats[ci].append(d)
    la.dataProvider().addFeatures(feats)
    # capa de NAP
    ln = QgsVectorLayer('Point?crs=EPSG:32717&field=codigo:string(14)&field=pon:integer&field=nap:integer&field=poste_cs:string(20)'
                        '&field=viviendas:integer&field=split_1:string(5)&field=split_2:string(5)&field=puertos:integer'
                        '&field=acom_med:double(8,1)&field=acom_max:double(8,1)&field=n_sobre150:integer', 'n', 'memory')
    feats = []
    for ci in range(K):
        c = centers[ci]; d = np.array(stats[ci]) if stats[ci] else np.array([0.0])
        f = QgsFeature(ln.fields()); f.setGeometry(QgsGeometry.fromPointXY(QgsPointXY(*PX[c])))
        f.setAttributes([cod[ci], int(pon[ci]), nap_n[ci], str(postes[c]['cod']), len(stats[ci]), cfg['split1'], cfg['split2'],
                         cfg['puertos'], round(float(np.median(d)), 1), round(float(d.max()), 1), int((d > 150).sum())])
        feats.append(f)
    ln.dataProvider().addFeatures(feats)
    pn = OUT + f'Cajas_NAP_Opcion{op}.shp'; pa = OUT + f'Asignacion_Opcion{op}.shp'
    escribir(ln, pn); escribir(la, pa)
    # cargar en el proyecto
    for nm in (f'Cajas_NAP_Opcion{op}', f'Asignacion_Opcion{op}'):
        for l in P.mapLayersByName(nm): P.removeMapLayer(l)
    old = gdis.findGroup(cfg['nombre'])
    if old: gdis.removeChildNode(old)
    grp = gdis.insertGroup(0 if op == 'A' else 1, cfg['nombre'])
    LA = QgsVectorLayer(pa, f'Asignacion_Opcion{op}', 'ogr'); LN = QgsVectorLayer(pn, f'Cajas_NAP_Opcion{op}', 'ogr')
    random.seed(7); cats_l = []; cats_n = []
    for g in range(1, cfg['G'] + 1):
        col = QColor.fromHsv(int((g * 137.5) % 360), 200, 230)
        s = QgsLineSymbol.createSimple({'color': col.name(), 'width': '0.25'}); s.setOpacity(0.55)
        cats_l.append(QgsRendererCategory(g, s, f'PON {g:02d}'))
        m = QgsMarkerSymbol.createSimple({'name': 'square', 'color': col.name(), 'outline_color': 'black', 'size': '2.6'})
        cats_n.append(QgsRendererCategory(g, m, f'PON {g:02d}'))
    LA.setRenderer(QgsCategorizedSymbolRenderer('pon', cats_l))
    LN.setRenderer(QgsCategorizedSymbolRenderer('pon', cats_n))
    pal = QgsPalLayerSettings(); pal.fieldName = 'codigo'; pal.enabled = True
    tf = QgsTextFormat(); tf.setSize(7); b = QgsTextBufferSettings(); b.setEnabled(True); b.setSize(0.8); tf.setBuffer(b)
    pal.setFormat(tf); LN.setLabeling(QgsVectorLayerSimpleLabeling(pal)); LN.setLabelsEnabled(True)
    P.addMapLayer(LN, False); P.addMapLayer(LA, False)
    grp.addLayer(LN); grp.addLayer(LA)
    grp.setItemVisibilityChecked(op == 'A')
    d = np.array([x[2] for x in filas]); v = np.array([len(stats[ci]) for ci in range(K)])
    resumen[op] = dict(nap=K, viv_min=int(v.min()), viv_med=float(v.mean()), viv_max=int(v.max()),
                       p50=float(np.median(d)), p90=float(np.percentile(d, 90)), max=float(d.max()), sobre150=int((d > 150).sum()),
                       naps_con_sobre150=int(sum(1 for ci in range(K) if any(x > 150 for x in stats[ci]))),
                       nap_por_pon=sorted(set(np.bincount(pon)[1:].tolist())))
print(resumen)
