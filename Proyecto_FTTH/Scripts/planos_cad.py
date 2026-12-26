# Genera el juego de planos en DXF (UTM 17S, WGS84, metros) y su PDF desde las capas del proyecto.
# Uso (desde Scripts/): uv run --no-project --with ezdxf --with pymupdf --with pyshp --with pyproj python planos_cad.py
# El DXF se abre en OpenCAD Studio, se revisa y se guarda como DWG.
import glob, math, os, xml.etree.ElementTree as ET
from collections import defaultdict
import ezdxf, pymupdf, pyproj, shapefile
from ezdxf.enums import TextEntityAlignment as A
from ezdxf.addons.drawing import RenderContext, Frontend, layout as dl, pymupdf as pmb, config as cfgm

aut = pyproj.Transformer.from_crs(4326, 32717, always_xy=True)
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SAL = os.path.join(R, 'Planos', 'Planos_ISP_FTTH')
leer = lambda f: shapefile.Reader(os.path.join(R, 'Capas', f), encoding='utf-8')
utm = lambda p: aut.transform(*p[:2]) if abs(p[0]) < 1000 else tuple(p[:2])  # zona y edificaciones vienen en grados
pol = lambda s: [[utm(q) for q in s.points[a:b]] for a, b in zip(list(s.parts), list(s.parts[1:]) + [len(s.points)])]

doc = ezdxf.new('R2013', setup=True); doc.units = 6; doc.header['$LTSCALE'] = 1
doc.styles.add('PLANO', font='arial.ttf'); doc.styles.add('PLANOB', font='arialbd.ttf')
ms = doc.modelspace()
CAPAS = {  # nombre: (color, grosor en 1/100 mm, tipo de línea)
    'BASE_EDIFICACIONES': (253, 9, 'CONTINUOUS'), 'BASE_VIAS': (9, 18, 'CONTINUOUS'), 'BASE_RIO': (151, 35, 'CONTINUOUS'),
    'BASE_ZONA': (140, 50, 'DASHDOT'), 'POSTES': (8, 13, 'CONTINUOUS'), 'TRONCAL_96': (6, 100, 'CONTINUOUS'), 'TRONCAL_48': (1, 80, 'CONTINUOUS'),
    'TRONCAL_24': (30, 60, 'CONTINUOUS'), 'TRONCAL_12': (12, 40, 'CONTINUOUS'), 'DISTRIBUCION_F1': (5, 25, 'CONTINUOUS'),
    'DISTRIBUCION_F2': (134, 25, 'CONTINUOUS'), 'CAJAS_NAP': (94, 25, 'CONTINUOUS'), 'MUFAS_SECTOR': (1, 35, 'CONTINUOUS'),
    'MANGAS_DERIVACION': (30, 30, 'CONTINUOUS'), 'NODO_POP': (6, 50, 'CONTINUOUS'), 'OBSERVACIONES': (220, 40, 'CONTINUOUS'),
    'TXT_VIAS': (8, 13, 'CONTINUOUS'), 'TXT_NAP': (96, 18, 'CONTINUOUS'), 'TXT_MUFAS': (14, 18, 'CONTINUOUS'), 'TXT_OBS': (220, 25, 'CONTINUOUS'),
    'TXT_SECTOR': (7, 30, 'CONTINUOUS'), 'COTA_VANOS': (250, 13, 'CONTINUOUS'), 'COTAS': (7, 18, 'CONTINUOUS'), 'DETALLE': (7, 35, 'CONTINUOUS'),
    'DETALLE_FINO': (8, 18, 'CONTINUOUS'), 'TEXTO': (7, 18, 'CONTINUOUS'), 'MARCO': (7, 50, 'CONTINUOUS'), 'VENTANAS': (8, 25, 'CONTINUOUS')}
for n, (c, w, lt) in CAPAS.items():
    w = min(ezdxf.lldxf.const.VALID_DXF_LINEWEIGHTS, key=lambda v: abs(v - w))
    doc.layers.add(n, color=c, lineweight=w, linetype=lt)
doc.linetypes.add('PUENTE', [2.0, 1.4, -0.6])


def txt(s, t, p, h, al=A.LEFT, capa='TEXTO', rot=0, neg=False, color=None):
    d = dict(layer=capa, style='PLANOB' if neg else 'PLANO', rotation=rot)
    if color is not None: d['color'] = color
    return s.add_text(t, height=h, dxfattribs=d).set_placement(p, align=al)


def rec(s, x, y, w, h, capa='DETALLE', color=None, relleno=None):
    p = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    if relleno is not None:
        q = s.add_hatch(color=relleno, dxfattribs={'layer': capa}); q.paths.add_polyline_path(p, is_closed=True)
    e = s.add_lwpolyline(p, close=True, dxfattribs={'layer': capa})
    if color is not None: e.dxf.color = color


lin = lambda s, a, b, capa='DETALLE', **k: s.add_line(a, b, dxfattribs=dict(layer=capa, **k))


# --- simbología (bloques en metros del terreno) ---
def bloque(n, f):
    b = doc.blocks.new(n); f(b)


def _nap(b, c):
    q = b.add_hatch(color=c); q.paths.add_polyline_path([(-2.2, -2.2), (2.2, -2.2), (2.2, 2.2), (-2.2, 2.2)], is_closed=True)
    b.add_lwpolyline([(-2.2, -2.2), (2.2, -2.2), (2.2, 2.2), (-2.2, 2.2)], close=True, dxfattribs={'color': 7})


bloque('NAP_F1', lambda b: _nap(b, 94)); bloque('NAP_F2', lambda b: _nap(b, 52))


def _muf(b):
    q = b.add_hatch(color=1); q.paths.add_polyline_path([(-4, -3), (4, -3), (0, 4.6)], is_closed=True)
    b.add_lwpolyline([(-4, -3), (4, -3), (0, 4.6)], close=True, dxfattribs={'color': 7})


def _man(b):
    q = b.add_hatch(color=30); q.paths.add_polyline_path([(-3, 0), (0, -3), (3, 0), (0, 3)], is_closed=True)
    b.add_lwpolyline([(-3, 0), (0, -3), (3, 0), (0, 3)], close=True, dxfattribs={'color': 7})


def _pop(b):
    p = [((9 if i % 2 == 0 else 3.8) * math.sin(i * math.pi / 5), (9 if i % 2 == 0 else 3.8) * math.cos(i * math.pi / 5)) for i in range(10)]
    q = b.add_hatch(color=6); q.paths.add_polyline_path(p, is_closed=True); b.add_lwpolyline(p, close=True, dxfattribs={'color': 7})


bloque('MUFA', _muf); bloque('MANGA', _man); bloque('POP', _pop)
bloque('POSTE', lambda b: b.add_circle((0, 0), 0.7)); bloque('OBS', lambda b: b.add_circle((0, 0), 9))

# --- base ---
zona = pol(leer('Base/Zona_cobertura').shape(0))[0]
X0, X1 = min(p[0] for p in zona) - 60, max(p[0] for p in zona) + 60
Y0, Y1 = min(p[1] for p in zona) - 60, max(p[1] for p in zona) + 60
ms.add_lwpolyline(zona, close=True, dxfattribs={'layer': 'BASE_ZONA', 'ltscale': 1.5})
for s in leer('Base/Edificaciones').shapes():
    for a in pol(s): ms.add_lwpolyline(a, close=True, dxfattribs={'layer': 'BASE_EDIFICACIONES'})
NO = {'footway', 'path', 'steps', 'corridor', 'cycleway', 'bridleway', 'construction', 'proposed', 'platform', 'track', 'rest_area'}
vistos, vias = set(), defaultdict(list)
for f in sorted(glob.glob(os.path.join(R, 'Scripts/datos/osm/t?.osm'))):
    r = ET.parse(f).getroot(); nod = {n.get('id'): aut.transform(float(n.get('lon')), float(n.get('lat'))) for n in r.iter('node')}
    for w in r.iter('way'):
        if w.get('id') in vistos: continue
        vistos.add(w.get('id')); t = {k.get('k'): k.get('v') for k in w.iter('tag')}
        capa = 'BASE_RIO' if t.get('waterway') in ('river', 'stream') else 'BASE_VIAS' if t.get('highway') and t['highway'] not in NO else None
        if not capa: continue
        tr, act = [], []
        for p in (nod[n.get('ref')] for n in w.iter('nd') if n.get('ref') in nod):
            if X0 < p[0] < X1 and Y0 < p[1] < Y1: act.append(p)
            else:
                if len(act) > 1: tr.append(act)
                act = []
        if len(act) > 1: tr.append(act)
        for a in tr:
            ms.add_lwpolyline(a, dxfattribs={'layer': capa})
            if t.get('name'): vias[(t['name'], capa)] += list(zip(a, a[1:]))

# --- etiquetas sin solape ---
ocup = defaultdict(list)


def libre(cx, cy, w, h, rot=0, guarda=True):
    c, s = abs(math.cos(rot)), abs(math.sin(rot)); W, H = (w * c + h * s) / 2, (w * s + h * c) / 2
    b = (cx - W, cy - H, cx + W, cy + H); cel = [(i, j) for i in range(int(b[0] // 40), int(b[2] // 40) + 1) for j in range(int(b[1] // 40), int(b[3] // 40) + 1)]
    if any(b[0] < o[2] and o[0] < b[2] and b[1] < o[3] and o[1] < b[3] for k in cel for o in ocup[k]): return False
    if guarda: [ocup[k].append(b) for k in cel]
    return True


def etiqueta(t, x, y, h, capa, sep):
    w = len(t) * h * 0.68
    for r in (sep, sep * 1.8, sep * 2.8):
        for dx, dy in ((1, 1), (1, -1), (-1, 1), (-1, -1), (1, 0), (-1, 0), (0, 1), (0, -1)):
            cx, cy = x + dx * (r + w / 2 if dx else 0), y + dy * (r + h / 2)
            if libre(cx, cy, w, h * 1.15): txt(ms, t, (cx, cy), h, A.MIDDLE_CENTER, capa); return 1
    txt(ms, t, (x + sep, y + sep), h, A.LEFT, capa); return 0


naps = [(s.shape.points[0], s.record) for s in leer('Diseno/Cajas_NAP_OpcionB').shapeRecords()]
mufas = [(s.shape.points[0], s.record) for s in leer('Diseno/Mufas').shapeRecords()]
obs = [(s.shape.points[0], s.record) for s in leer('Diseno/Observaciones_Red').shapeRecords()]
red = [(s.shape.points, s.record) for s in leer('Diseno/Red_Fibra').shapeRecords()]
POP = aut.transform(*leer('Diseno/Nodo_PoP').shape(0).points[0])
for s in leer('Diseno/Postes_Red').shapes(): ms.add_blockref('POSTE', s.points[0], dxfattribs={'layer': 'POSTES'})
for (p, _), l in [(m, 8) for m in mufas] + [(n, 5) for n in naps]: libre(p[0], p[1], l, l)
libre(*POP, 19, 19)
# red: la distribución se desplaza cuando comparte vano con la troncal
clave = lambda pts: tuple(sorted((round(p[0]), round(p[1])) for p in (pts[0], pts[-1])))
tron = {clave(p) for p, r in red if r['tipo'] == 'troncal'}; vanos = {}; usados = defaultdict(int)
for pts, r in sorted(red, key=lambda q: q[1]['tipo'] != 'troncal'):
    k = clave(pts); n = usados[k]; usados[k] += 1; vanos.setdefault(k, (pts, r['long_m']))
    a, b = (pts[0], pts[-1]) if tuple(pts[0]) < tuple(pts[-1]) else (pts[-1], pts[0])
    L = math.dist(a, b) or 1; d = 1.5 * ((n + 1) // 2) * (1 if n % 2 else -1); nx, ny = -(b[1] - a[1]) / L * d, (b[0] - a[0]) / L * d
    capa = 'TRONCAL_%d' % r['hilos'] if r['tipo'] == 'troncal' else 'DISTRIBUCION_F%d' % r['fase']
    ms.add_lwpolyline([(p[0] + nx, p[1] + ny) for p in pts], dxfattribs={'layer': capa})
for p, r in naps: ms.add_blockref('NAP_F%d' % r['fase'], p, dxfattribs={'layer': 'CAJAS_NAP'})
for p, r in mufas: ms.add_blockref('MUFA' if r['tipo'] == 'sector' else 'MANGA', p, dxfattribs={'layer': 'MUFAS_SECTOR' if r['tipo'] == 'sector' else 'MANGAS_DERIVACION'})
for p, r in obs: ms.add_blockref('OBS', p, dxfattribs={'layer': 'OBSERVACIONES'})
ms.add_blockref('POP', POP, dxfattribs={'layer': 'NODO_POP'})
cho = 0
for p, r in mufas: cho += not etiqueta(r['codigo'], *p, 4.2, 'TXT_MUFAS', 5)
for p, r in obs: cho += not etiqueta(r['codigo'], *p, 5, 'TXT_OBS', 9)
etiqueta('NODO PoP', *POP, 6, 'TXT_MUFAS', 10)
for p, r in naps: cho += not etiqueta(r['codigo'].replace('PON', 'P'), *p, 3.4, 'TXT_NAP', 3)
sincota = 0
for pts, l in vanos.values():
    a, b = pts[0], pts[-1]; L = math.dist(a, b); t = '%.0f' % l
    ang = math.atan2(b[1] - a[1], b[0] - a[0]); ang = ang + math.pi if ang <= -math.pi / 2 else ang - math.pi if ang > math.pi / 2 else ang
    for f, d in ((.5, 2.9), (.5, -2.9), (.3, 2.9), (.7, 2.9), (.3, -2.9), (.7, -2.9)):
        x, y = a[0] + (b[0] - a[0]) * f - math.sin(ang) * d, a[1] + (b[1] - a[1]) * f + math.cos(ang) * d
        if libre(x, y, len(t) * 1.7, 2.4, ang): txt(ms, t, (x, y), 2.4, A.MIDDLE_CENTER, 'COTA_VANOS', math.degrees(ang)); break
    else: sincota += 1
for (n, capa), seg in vias.items():
    pu = []
    for a, b in sorted(seg, key=lambda q: -math.dist(*q)):
        x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        if any(math.dist((x, y), q) < 420 for q in pu) or len(pu) > 5: continue
        ang = math.atan2(b[1] - a[1], b[0] - a[0]); ang = ang + math.pi if ang <= -math.pi / 2 else ang - math.pi if ang > math.pi / 2 else ang
        h = 4.6 if capa == 'BASE_RIO' else 3.6
        if math.dist(a, b) < 12 or not libre(x, y, len(n) * h * .62, h, ang): continue
        pu.append((x, y)); txt(ms, n, (x, y), h, A.MIDDLE_CENTER, 'TXT_VIAS', math.degrees(ang), color=151 if capa == 'BASE_RIO' else None)
for k in range(1, 33):
    q = [p for p, r in naps if r['pon'] == k]
    x, y = sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q)
    e = ms.add_text('%02d' % k, height=26, dxfattribs={'layer': 'TXT_SECTOR', 'style': 'PLANOB', 'color': 5 if q and k <= 16 else 134}); e.set_placement((x, y), align=A.MIDDLE_CENTER)
G1 = 'TXT_GENERAL'; doc.layers.add(G1, color=8, lineweight=18); og = [(p[0] - 30, p[1] - 22, p[0] + 30, p[1] + 22) for p in [POP]]
for k in range(1, 33):
    q = [p for p, r in naps if r['pon'] == k]; cxk, cyk = sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q); og.append((cxk - 22, cyk - 15, cxk + 22, cyk + 15))


def general(t_, x, y, h, ang=0, color=None, **k):
    w = len(t_) * h * .62; c, s_ = abs(math.cos(ang)), abs(math.sin(ang)); a, b = (w * c + h * s_) / 2, (w * s_ + h * c) / 2; q = (x - a, y - b, x + a, y + b)
    if any(q[0] < o[2] and o[0] < q[2] and q[1] < o[3] and o[1] < q[3] for o in og): return False
    og.append(q); txt(ms, t_, (x, y), h, A.MIDDLE_CENTER, G1, math.degrees(ang), color=color, **k); return True


for p, r in obs: any(general(r['codigo'], p[0] + dx, p[1] + dy, 9.5, color=220) for dx, dy in ((34, 8), (-34, 8), (34, -8), (-34, -8), (0, 18), (0, -18)))
any(general('NODO PoP', POP[0] + dx, POP[1] + dy, 11, color=6, neg=True) for dx, dy in ((62, -32), (-62, -32), (0, -32), (0, 34), (62, 32)))
for (n, capa), seg in sorted(vias.items()):
    if not (capa == 'BASE_RIO' or n.startswith(('Avenida', 'Circunv', 'Paseo'))) or n == 'Paseo Guatana': continue
    pu = []
    for a, b in sorted(seg, key=lambda q: -math.dist(*q)):
        x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        if len(pu) > 1 or any(math.dist((x, y), q) < 700 for q in pu): continue
        ang = math.atan2(b[1] - a[1], b[0] - a[0]); ang = ang + math.pi if ang <= -math.pi / 2 else ang - math.pi if ang > math.pi / 2 else ang
        if general(n.replace('Avenida', 'Av.'), x, y, 9, ang, 151 if capa == 'BASE_RIO' else None): pu.append((x, y))
print('etiquetas forzadas', cho, 'vanos', len(vanos), 'vanos sin cota', sincota)

# --- láminas A1 ---
N = 9; COL = 152; W, H = 841, 594
EQ = 'Erick Cajamarca · Emilio Nicolalde · Diego Portilla'


def lamina(num, titulo, escala, leyenda=False):
    s = doc.layouts.new('L-%02d' % num); s.page_setup(size=(W, H), margins=(0, 0, 0, 0), units='mm')
    rec(s, 25, 10, W - 35, H - 20, 'MARCO'); x = W - 10 - COL; lin(s, (x, 10), (x, H - 10), 'MARCO')
    for y in (28, 46, 62, 78, 112): lin(s, (x, y), (W - 10, y), 'MARCO')
    lin(s, (x + 76, 10), (x + 76, 46), 'MARCO')
    txt(s, 'Lámina', (x + 80, 22.5), 2.5); txt(s, 'L-%02d de %02d' % (num, N), (x + 80, 13.5), 6, neg=True)
    txt(s, 'Escala (A1)', (x + 4, 22.5), 2.5); txt(s, escala, (x + 4, 13.5), 5, neg=True)
    txt(s, 'Fecha', (x + 4, 40.5), 2.5); txt(s, 'Diciembre de 2026', (x + 4, 32), 4); txt(s, 'Revisó / aprobó', (x + 80, 40.5), 2.5)
    txt(s, 'Elaboró', (x + 4, 56.5), 2.5); txt(s, EQ, (x + 4, 49.5), 3.6)
    txt(s, 'Contenido', (x + 4, 72.5), 2.5); txt(s, titulo, (x + 4, 65.5), 4.2, neg=True)
    txt(s, 'UNIVERSIDAD DE CUENCA', (x + 4, 104), 4.5, neg=True); txt(s, 'Facultad de Ingeniería · Telecomunicaciones', (x + 4, 97.5), 3.5)
    txt(s, 'Diseño de un ISP FTTH XGS-PON para 960 clientes', (x + 4, 89), 3.8); txt(s, 'Planificación de Proyectos de Telecomunicaciones', (x + 4, 82.5), 3.2)
    return s, x


def norte(s, x, y):
    s.add_lwpolyline([(x, y), (x + 5, y - 3), (x, y + 14), (x - 5, y - 3)], close=True, dxfattribs={'layer': 'DETALLE'})
    q = s.add_hatch(color=7, dxfattribs={'layer': 'DETALLE'}); q.paths.add_polyline_path([(x, y), (x, y + 14), (x - 5, y - 3)], is_closed=True)
    txt(s, 'N', (x, y + 16), 6, A.CENTER, neg=True)


def barra(s, x, y, esc, paso):
    m = paso * 1000 / esc
    for i in range(4): rec(s, x + i * m, y, m, 2.5, 'DETALLE', relleno=7 if i % 2 == 0 else 255)
    for i in range(5): txt(s, '%d' % (i * paso), (x + i * m, y + 4), 2.8, A.CENTER)
    txt(s, 'metros', (x + 4 * m + 8, y + 4), 2.8)


LEY = [('TRONCAL_96', 'Troncal ADSS 96 hilos'), ('TRONCAL_48', 'Troncal ADSS 48 hilos'), ('TRONCAL_24', 'Troncal ADSS 24 hilos'), ('TRONCAL_12', 'Troncal ADSS 12 hilos'),
       ('DISTRIBUCION_F1', 'Distribución ADSS 12 hilos, fase 1'), ('DISTRIBUCION_F2', 'Distribución ADSS 12 hilos, fase 2'), ('BASE_ZONA', 'Límite de la zona de cobertura'),
       ('BASE_VIAS', 'Eje de vía (OpenStreetMap)'), ('BASE_RIO', 'Río o quebrada'), ('BASE_EDIFICACIONES', 'Edificación')]
SIM = [('POP', 1, 'Nodo PoP (OLT)', 'NODO_POP'), ('MUFA', 1, 'Mufa de sector, splitter 1:8', 'MUFAS_SECTOR'), ('MANGA', 1, 'Manga de derivación', 'MANGAS_DERIVACION'),
       ('NAP_F1', 1, 'Caja NAP fase 1, splitter 1:4', 'CAJAS_NAP'), ('NAP_F2', 1, 'Caja NAP fase 2, splitter 1:4', 'CAJAS_NAP'), ('POSTE', 1, 'Poste de CENTROSUR ocupado', 'POSTES'), ('OBS', .45, 'Observación de obra (OB)', 'OBSERVACIONES')]


def leyenda(s, x, y):
    txt(s, 'SIMBOLOGÍA', (x + 4, y), 5, neg=True); y -= 9
    for c, t in LEY: lin(s, (x + 5, y + 1.2), (x + 25, y + 1.2), c); txt(s, t, (x + 30, y), 3.4); y -= 7
    y -= 2
    for b, e, t, c in SIM: s.add_blockref(b, (x + 15, y + 1.2), dxfattribs={'layer': c, 'xscale': e * .5, 'yscale': e * .5}); txt(s, t, (x + 30, y), 3.4); y -= 8
    return y


def notas(s, x, y, L, tit='NOTAS'):
    txt(s, tit, (x + 4, y), 5, neg=True); y -= 8
    for t in L: txt(s, t, (x + 4, y), 3.1); y -= 5.4
    return y


def ventana(s, x, y, w, h, cx, cy, esc, congela=()):
    v = s.add_viewport(center=(x + w / 2, y + h / 2), size=(w, h), view_center_point=(cx, cy), view_height=h * esc / 1000, status=2, dxfattribs={'layer': 'VENTANAS'})
    v.frozen_layers = list(congela); rec(s, x, y, w, h, 'MARCO')
    paso = {4000: 200, 2000: 100, 500: 50}[esc]; gx0, gy0 = cx - w * esc / 2000, cy - h * esc / 2000
    g = math.ceil(gx0 / paso) * paso
    while g < gx0 + w * esc / 1000:
        px = x + (g - gx0) * 1000 / esc
        lin(s, (px, y), (px, y + 3), 'MARCO'); lin(s, (px, y + h), (px, y + h - 3), 'MARCO'); txt(s, 'E %d' % g, (px + 1, y - 4), 2.5) if px < x + w - 18 else None; g += paso
    g = math.ceil(gy0 / paso) * paso
    while g < gy0 + h * esc / 1000:
        py = y + (g - gy0) * 1000 / esc
        lin(s, (x, py), (x + 3, py), 'MARCO'); lin(s, (x + w, py), (x + w - 3, py), 'MARCO'); txt(s, 'N %d' % g, (x - 1.5, py + 1), 2.5, rot=90) if py < y + h - 20 else None; g += paso


VX, VY, VW, VH = 33, 19, W - 10 - COL - 33 - 4, H - 19 - 14
CX, CY = (X0 + X1) / 2, (Y0 + Y1) / 2
NB = ['Coordenadas UTM zona 17 Sur, datum WGS84. Unidades: metros.', 'El número junto a cada vano es su longitud en metros.', 'P01-N1 = caja NAP 1 del sector PON01.', 'Vano máximo urbano: 50 m (ARCOTEL-2026-0086).', 'Toda posición de poste se valida en campo antes de construir.']
g = math.radians(168); e_ = (POP[0] + 1000 * math.cos(g), POP[1] + 1000 * math.sin(g))
ms.add_line(POP, e_, dxfattribs={'layer': G1, 'color': 140, 'lineweight': 18, 'linetype': 'DASHED', 'ltscale': 12}); ms.add_solid([e_, (e_[0] + 24 * math.cos(g + math.pi - .16), e_[1] + 24 * math.sin(g + math.pi - .16)), (e_[0] + 24 * math.cos(g + math.pi + .16), e_[1] + 24 * math.sin(g + math.pi + .16))], dxfattribs={'layer': G1, 'color': 140})
txt(ms, 'R = 1000 m', (POP[0] + 880 * math.cos(g) - 0, POP[1] + 880 * math.sin(g) + 13), 11, A.MIDDLE_CENTER, G1, math.degrees(g) - 180, True, 140)
s, x = lamina(1, 'Planta general de la red', '1:4000')
ventana(s, VX, VY, VW, VH, CX, CY, 4000, ('TXT_NAP', 'COTA_VANOS', 'TXT_MUFAS', 'TXT_OBS', 'TXT_VIAS', 'POSTES', 'BASE_EDIFICACIONES'))
y = leyenda(s, x, H - 24); txt(s, '01 a 32 = sector PON (16 en cada fase)', (x + 4, y), 3.4); y -= 10
Lk = lambda t, h=None, f=None: sum(r['long_m'] for _, r in red if r['tipo'] == t and (h is None or r['hilos'] == h) and (f is None or r['fase'] == f))
txt(s, 'CANTIDADES DEL TRAZADO', (x + 4, y), 5, neg=True); y -= 8
for t, a, b in [('', 'Fase 1', 'Fase 2')] + [('Troncal %d hilos (m)' % h, '%.0f' % Lk('troncal', h, 1), '%.0f' % Lk('troncal', h, 2)) for h in (96, 48, 24, 12)] + \
        [('Distribución 12 hilos (m)', '%.0f' % Lk('distribucion', None, 1), '%.0f' % Lk('distribucion', None, 2))] + \
        [('Mufas de sector (u)', *['%d' % sum(1 for _, r in mufas if r['tipo'] == 'sector' and r['fase'] == f) for f in (1, 2)]), ('Mangas de derivación (u)', *['%d' % sum(1 for _, r in mufas if r['tipo'] != 'sector' and r['fase'] == f) for f in (1, 2)]),
         ('Cajas NAP (u)', *['%d' % sum(1 for _, r in naps if r['fase'] == f) for f in (1, 2)])]:
    txt(s, t, (x + 4, y), 3.3); txt(s, a, (x + 95, y), 3.3, A.RIGHT); txt(s, b, (x + 125, y), 3.3, A.RIGHT); y -= 5.6
y = notas(s, x, y - 5, [NB[0], 'El límite sur de la zona es la Circunvalación Sur.', 'Los cuadrantes se detallan en las láminas L-02 a L-05,', 'el Nodo PoP en L-06 y las observaciones OB en el informe.'])
norte(s, x + 135, H - 40); barra(s, x + 10, 118, 4000, 100)
QX, QY = (X1 - X0) / 2 - VW, (Y1 - Y0) / 2 - VH
for i, (n, sx, sy) in enumerate((('noroeste', -1, 1), ('noreste', 1, 1), ('suroeste', -1, -1), ('sureste', 1, -1))):
    s, x = lamina(2 + i, 'Red de acceso, cuadrante ' + n, '1:2000'); ventana(s, VX, VY, VW, VH, CX + sx * QX, CY + sy * QY, 2000, ('TXT_SECTOR',))
    y = leyenda(s, x, H - 24); y = notas(s, x, y - 6, NB)
    kx, ky = x + 8, 140; txt(s, 'UBICACIÓN DE LA LÁMINA', (x + 4, ky + 66), 4, neg=True); rec(s, kx, ky, 60, 60)
    rec(s, kx + (30 if sx > 0 else 0), ky + (30 if sy > 0 else 0), 30, 30, relleno=254)
    norte(s, x + 110, 160); barra(s, x + 10, 118, 2000, 50)
s, x = lamina(6, 'Salida del Nodo PoP y cruce Santa Lucía', '1:500')
D6 = 'COTAS_POP'; doc.layers.add(D6, color=7, lineweight=18)
cx6, cy6 = POP[0] + 72, POP[1] - 45
def chico(t, p, h, dx=3.2):
    w = len(t) * h * .7
    for f in (1, 1.6, 2.4, 3.4, 4.6):
        c = next((q for q in ((p[0] + sx * (dx * f + w / 2), p[1] + sy * (dx * f + h / 2)) for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1), (0, 1), (0, -1), (1, 0), (-1, 0))) if libre2(q, w, h)), None)
        if c: break
    else: print('L-06 sin sitio', t); return
    txt(ms, t, c, h, A.MIDDLE_CENTER, D6, neg=True)


oc6 = []


def libre2(c, w, h):
    b = (c[0] - w / 2, c[1] - h / 2, c[0] + w / 2, c[1] + h / 2)
    if any(b[0] < o[2] and o[0] < b[2] and b[1] < o[3] and o[1] < b[3] for o in oc6): return False
    oc6.append(b); return True


tr6 = [(a, b, r) for pts, r in red if r['tipo'] == 'troncal' for a, b in zip(pts, pts[1:]) if math.dist(a, b) > 7]
for a, b, r in tr6:  # reserva el espacio de cotas y nombres de cable
    for k in range(9): q = (a[0] + (b[0] - a[0]) * k / 8, a[1] + (b[1] - a[1]) * k / 8); oc6.append((q[0] - 4, q[1] - 4, q[0] + 4, q[1] + 4))
for lst, h in ((mufas, 2), (naps, 1.7), (obs, 2.4)):
    for p, r in lst:
        if abs(p[0] - cx6) < 155 and abs(p[1] - cy6) < 140: chico(r['codigo'].replace('PON', 'P') if lst is naps else r['codigo'], p, h, 9 if lst is obs else 3)
chico('NODO PoP', POP, 2.8, 8)
for p0, p1, r in tr6:
    pts = (p0, p1)
    if abs(pts[0][0] - cx6) < 150 and abs(pts[0][1] - cy6) < 125 and abs(pts[-1][0] - cx6) < 150 and abs(pts[-1][1] - cy6) < 125:
        a, b = sorted((tuple(pts[0]), tuple(pts[-1])))
        d = ms.add_aligned_dim(p1=a, p2=b, distance=4.2, dimstyle='EZDXF', override={'dimtxt': 1.5, 'dimasz': 1.2, 'dimexe': .5, 'dimexo': .8, 'dimdec': 1, 'dimtxsty': 'PLANO', 'dimblk': '', 'dimtad': 1, 'dimscale': 1, 'dimlfac': 1, 'dimpost': '<> m'}, dxfattribs={'layer': D6}); d.render()
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); g = math.atan2(b[1] - a[1], b[0] - a[0])
        if math.dist(a, b) > 12: txt(ms, '%s · %dH' % (r['cable'], r['hilos']), (m[0] + math.sin(g) * 3.2, m[1] - math.cos(g) * 3.2), 1.4, A.MIDDLE_CENTER, D6, math.degrees(g))
ventana(s, VX, VY, VW, VH, cx6, cy6, 500, ('TXT_SECTOR', 'COTA_VANOS', 'TXT_NAP', 'TXT_MUFAS', 'TXT_OBS'))
for l in list(doc.layouts)[1:]:
    if l.name.startswith('L-'):
        for v in l.query('VIEWPORT'):
            if v.dxf.status > 1 or v.dxf.id > 1: v.frozen_layers = list(v.frozen_layers) + ([D6] if l.name != 'L-06' else []) + ([G1] if l.name != 'L-01' else [])
y = leyenda(s, x, H - 24)
notas(s, x, y - 6, [NB[0], 'TR-xx · nnH = código del cable troncal y número de hilos.', 'OB-15: cruce del río por el puente peatonal Santa Lucía,', 'en tubería metálica galvanizada y con permiso del GAD.', 'Los postes son de CENTROSUR y se usan por arriendo.'])
norte(s, x + 135, H - 40); barra(s, x + 10, 118, 500, 10)

# --- L-07 unifilar ---
s, x = lamina(7, 'Diagrama unifilar óptico', 'Sin escala')
txt(s, 'DIAGRAMA UNIFILAR DE LA ODN: OLT, TRONCAL, SPLITTER 1:8 EN MUFA, SPLITTER 1:4 EN CAJA NAP', (40, H - 26), 5, neg=True)
XS = {'olt': 40, 'odf': 96, 'tr': 134, 'mu': 440, 'na': 520, 'on': 622}
for k, t in (('olt', 'OLT y puerto'), ('odf', 'ODF'), ('tr', 'Cables troncales recorridos y longitud hasta la mufa'), ('mu', 'Mufa (1:8)'), ('na', 'Cajas NAP (1:4)'), ('on', 'Clientes')): txt(s, t, (XS[k], H - 38), 3.6, neg=True)
tr = {}
for _, r in red:
    if r['tipo'] == 'troncal': q = tr.setdefault(r['cable'], [0, set(int(v) for v in r['sectores'].split(',')), r['hilos']]); q[0] += r['long_m']
tr['TR-01'][1] = set(range(1, 33))  # el atributo del shapefile se corta en 80 caracteres
dy = 15.6; ytop = H - 50
for f in (0, 1):
    yb = ytop - (16 * f + 15) * dy - 5; rec(s, 38, yb, 40, 16 * dy - 2, relleno=254 if f == 0 else 255); txt(s, 'OLT-%d · fase %d' % (f + 1, f + 1), (43, yb + 8 * dy), 4, A.MIDDLE_CENTER, rot=90, neg=True)
for k in range(1, 33):
    y = ytop - (k - 1) * dy; q = [r for _, r in naps if r['pon'] == k]; col = 5 if k <= 16 else 134
    ca = sorted((c for c in tr if k in tr[c][1]), key=lambda c: (-len(tr[c][1]), c)); lt = sum(tr[c][0] for c in ca)
    txt(s, 'PON%02d' % k, (52, y - 1.6), 3.6, neg=True); lin(s, (78, y), (XS['on'], y), color=col, lineweight=30)
    rec(s, XS['odf'], y - 3.5, 22, 7, relleno=255); txt(s, '2 hilos', (XS['odf'] + 11, y), 3, A.MIDDLE_CENTER)
    txt(s, ' > '.join('%s (%dH)' % (c, tr[c][2]) for c in ca), (XS['tr'], y + 1.6), 2.5); txt(s, '%.0f m' % lt, (XS['mu'] - 5, y - 4), 2.8, A.RIGHT)
    s.add_lwpolyline([(XS['mu'], y), (XS['mu'] + 9, y + 5), (XS['mu'] + 9, y - 5)], close=True, dxfattribs={'layer': 'MUFAS_SECTOR'}); txt(s, 'MUF-PON%02d' % k, (XS['mu'] + 12, y + 1.6), 3); txt(s, '1:8', (XS['mu'] + 12, y - 4), 2.8)
    for j in range(8):
        u = XS['na'] + j * 11
        rec(s, u, y - 3.5, 9, 7, 'CAJAS_NAP' if j < len(q) else 'DETALLE_FINO', relleno=255); txt(s, 'N%d' % (j + 1) if j < len(q) else 'res.', (u + 4.5, y), 2.6, A.MIDDLE_CENTER)
    txt(s, '%d ONT' % (4 * len(q)), (XS['on'] + 6, y - 1.6), 3.4)
y = notas(s, x, H - 24, ['Cada puerto atiende hasta 32 clientes (1:8 x 1:4).', 'Se instalan 240 cajas de 4 salidas: 960 clientes.', 'res. = salida del splitter 1:8 en reserva (16 en total).', 'La troncal lleva 2 hilos por sector: 1 activo y 1 de reserva.', 'La longitud es la del trazado poste a poste, sin reservas.'])
txt(s, 'PRESUPUESTO ÓPTICO DEL PEOR ENLACE', (x + 4, y - 6), 4.2, neg=True); y -= 14
for a, b in (('Fibra 2.05 km x 0.35 dB/km', '0.72'), ('Splitter 1:8', '10.50'), ('Splitter 1:4', '7.20'), ('4 conectores x 0.5 dB', '2.00'), ('11 empalmes x 0.1 dB', '1.10'), ('Margen de reserva', '3.00'), ('TOTAL (dB)', '24.5'), ('Límite clase N1 (dB)', '29.0'), ('Holgura (dB)', '4.5')):
    n_ = a.startswith(('TOTAL', 'Holg')); txt(s, a, (x + 4, y), 3.4, neg=n_); txt(s, b, (x + 120, y), 3.4, A.RIGHT, neg=n_); y -= 6
txt(s, 'Peor enlace: caja PON27-N2.', (x + 4, y - 2), 3.1)

# --- L-08 detalles acotados (dibujo en mm de papel; dimlfac da la medida real) ---
s, x = lamina(8, 'Detalles típicos de montaje', 'Indicada')


def cota(p1, p2, esc, dist, uni='m', dec=2, ang=None):
    f = esc / 1000 if uni == 'm' else esc
    o = {'dimtxt': 2.8, 'dimasz': 2.2, 'dimexe': 1, 'dimexo': 1, 'dimdec': dec, 'dimgap': 1, 'dimtxsty': 'PLANO', 'dimblk': '', 'dimtad': 1, 'dimscale': 1, 'dimlfac': f, 'dimzin': 0, 'dimpost': '<> ' + uni}
    s.add_aligned_dim(p1=p1, p2=p2, distance=dist, dimstyle='EZDXF', override=o, dxfattribs={'layer': 'COTAS'}).render()


def tit(t, e, px, py): txt(s, t, (px, py), 4.6, neg=True); txt(s, 'Escala ' + e, (px, py - 6), 3.2)


def poste(px, ps, e, h=10.2, emp=1.8):
    m = 1000 / e; s.add_lwpolyline([(px - .17 * m, ps - emp * m), (px + .17 * m, ps - emp * m), (px + .09 * m, ps + h * m), (px - .09 * m, ps + h * m)], close=True, dxfattribs={'layer': 'DETALLE'})


# A: alturas en poste, 1:75
e = 75; m = 1000 / e; ps = 385; px = 110; tit('A. Alturas en poste sobre acera', '1:75', 40, 560)
lin(s, (45, ps), (250, ps)); txt(s, 'Acera', (220, ps - 6), 3); poste(px, ps, e)
bt, fo = 7.0, 6.5
for h, t, c in ((bt, 'Red de baja tensión (altura variable)', 30), (fo, 'Cable ADSS del proyecto', 5)): lin(s, (60, ps + h * m), (205, ps + h * m), color=c, lineweight=50); txt(s, t, (125, ps + h * m + (2 if h == bt else -5)), 3, color=c)
rec(s, px + 1.5, ps + 5.5 * m, 5, 7, 'CAJAS_NAP', relleno=94); txt(s, 'Caja NAP', (px + 9, ps + 5.6 * m), 3)
cota((60, ps), (60, ps + fo * m), e, 0.01); cota((205, ps + fo * m), (205, ps + bt * m), e, -8)
lin(s, (150, ps + 5 * m), (240, ps + 5 * m), color=1, linetype='DASHED', ltscale=5); cota((235, ps), (235, ps + 5 * m), e, 0.01); txt(s, 'Mínimo 5 m', (208, ps + 5 * m + 2), 3, color=1)
cota((px - 2.4, ps - 1.8 * m), (px - 2.4, ps), e, 14); cota((px + 2.4, ps - 1.8 * m), (px + 2.4, ps + 10.2 * m), e, -150)
txt(s, 'Poste nuevo de 12 m (solo OB-01 a OB-07). Empotramiento 0.1H + 0.60, a confirmar con CENTROSUR.', (40, ps - 34), 2.8)
# B: cruce de calle, 1:100
e = 100; m = 10; ps = 425; ox = 330; tit('B. Cruce aéreo de calle y acometidas', '1:100', 300, 560)
lin(s, (300, ps), (660, ps)); C = 9 * m; pa, pb = ox + 60, ox + 60 + C + 2.4 * m
for p in (pa, pb): poste(p, ps, e, 9.0, 1.5)
lin(s, (pa + 12, ps), (pa + 12, ps - 2)); lin(s, (pb - 12, ps), (pb - 12, ps - 2)); lin(s, (pa + 12, ps - 2), (pb - 12, ps - 2)); txt(s, 'Calzada (ancho variable)', ((pa + pb) / 2, ps - 8), 3, A.CENTER)
s.add_spline([(pa, ps + 64), ((pa + pb) / 2, ps + 62), (pb, ps + 64)], dxfattribs={'layer': 'DISTRIBUCION_F1', 'lineweight': 50}); txt(s, 'Cable ADSS', ((pa + pb) / 2, ps + 67), 3, A.CENTER, color=5)
lin(s, (pa, ps + 60), (pb, ps + 60), color=1, linetype='DASHED', ltscale=5); cota(((pa + pb) / 2, ps), ((pa + pb) / 2, ps + 60), e, 0.01); txt(s, 'Mínimo 6 m', ((pa + pb) / 2 + 4, ps + 55), 3, color=1)
cs, co = pa - 62, pb + 24
for bx, t in ((cs, 'Predio misma acera'), (co, 'Predio acera opuesta')): rec(s, bx, ps, 42, 62 if bx == co else 45, 'DETALLE_FINO', relleno=254); txt(s, t, (bx + 21, ps + 8), 2.7, A.CENTER)
lin(s, (pa, ps + 62), (cs + 42, ps + 30), color=94); lin(s, (pb, ps + 64), (co, ps + 60), color=94)
cota((cs + 42, ps), (cs + 42, ps + 30), e, -8); cota((co, ps), (co, ps + 60), e, 8)
txt(s, 'Alturas mínimas de ingreso: 3 m en la misma acera y 6 m en la opuesta (ARCOTEL-2026-0086).', (300, ps - 20), 2.8)
# C: vano y reserva, 1:150
e = 150; m = 1000 / e; ps = 238; ox = 60; tit('C. Vano típico y reserva de cable', '1:150', 40, 325)
Lv = 33 * m; lin(s, (42, ps), (ox + Lv + 25, ps))
for p in (ox, ox + Lv): poste(p, ps, e, 9, 1.5)
s.add_spline([(ox, ps + 6.5 * m), (ox + Lv / 2, ps + 6.1 * m), (ox + Lv, ps + 6.5 * m)], dxfattribs={'layer': 'DISTRIBUCION_F1', 'lineweight': 50})
for d in (4.5, 13.5): s.add_ellipse((ox + m + d, ps + 5.5 * m), major_axis=(4.5, 0), ratio=.5, dxfattribs={'layer': 'DISTRIBUCION_F1'})
lin(s, (ox + m, ps + 5.5 * m), (ox + m, ps + 6.45 * m)); txt(s, 'Reserva en figura de 8', (ox + 30, ps + 5.3 * m), 3)
cota((ox, ps + 8 * m), (ox + m, ps + 8 * m), e, 4); cota((ox, ps), (ox + Lv, ps), e, -15)
txt(s, 'Vano promedio del proyecto; máximo urbano 50 m. Reserva a 1 m del poste, hasta el 40 % del vano.', (40, ps - 25), 2.8)
# D: caja NAP, esquema
tit('D. Interior de la caja NAP', 'esquemática', 345, 380); bx, by = 350, 235
rec(s, bx, by, 105, 115); txt(s, 'Entrada ADSS 12H', (bx - 2, by - 7), 3); lin(s, (bx + 18, by - 3), (bx + 18, by + 85), color=5, lineweight=50)
rec(s, bx + 10, by + 85, 32, 18, relleno=254); txt(s, 'Fusión', (bx + 26, by + 94), 3, A.MIDDLE_CENTER); lin(s, (bx + 42, by + 94), (bx + 50, by + 94), color=1)
rec(s, bx + 50, by + 86, 48, 16, relleno=254); txt(s, 'Splitter 1:4', (bx + 74, by + 94), 3, A.MIDDLE_CENTER); rec(s, bx + 24, by + 58, 20, 18, 'DETALLE_FINO'); txt(s, 'Espacio', (bx + 34, by + 69), 2.5, A.MIDDLE_CENTER); txt(s, '2.º 1:4', (bx + 34, by + 64), 2.5, A.MIDDLE_CENTER)
for j in range(8):
    u = bx + 34 + (j % 4) * 16; v = by + 10 + (1 - j // 4) * 20
    rec(s, u, v, 11, 11, relleno=254 if j < 4 else None); txt(s, str(j + 1), (u + 5.5, v + 5.5), 3, A.MIDDLE_CENTER)
    if j < 4: lin(s, (bx + 56 + j * 12, by + 86), (u + 5.5, v + 11), 'DETALLE_FINO')
txt(s, 'Salidas 1 a 4: clientes. 5 a 8: ampliación.', (bx - 2, by - 13), 2.8)
# E: bastidor 42U, 1:10
e = 10; U = 44.45 / e; tit('E. Bastidor del Nodo PoP (42U)', '1:10', 505, 380); bx, by = 535, 165; an = 482.6 / e; al = 42 * U
rec(s, bx, by, an, al); rec(s, bx - 5, by - 5, an + 10, al + 10, 'DETALLE_FINO')
for u, h, t in ((38, 4, 'ODF 96 puertos SC/APC'), (36, 1, 'OLT-1 XGS-PON 16 puertos'), (34, 1, 'OLT-2 XGS-PON (fase 2)'), (31, 1, 'Router MikroTik CCR2116'), (28, 1, 'Servidor Dell R360'), (1, 2, 'UPS APC 3 kVA')):
    rec(s, bx, by + (u - 1) * U, an, h * U, relleno=254); txt(s, '%s · %dU' % (t, h), (bx + an + 9, by + (u - 1 + h / 2) * U - 1.2), 2.8)
cota((bx, by), (bx, by + al), e, 15, 'mm', 0); cota((bx, by), (bx + an, by), e, -14, 'mm', 0); txt(s, 'Barra de puesta a tierra', (bx + an + 9, by - 3.6), 2.8); lin(s, (bx, by - 2.6), (bx + an + 7, by - 2.6), color=94, lineweight=70)
txt(s, 'Altura del ODF por confirmar con el modelo que se compre.', (505, by - 25), 2.8)
# F: cruce por puente, 1:25
e = 25; m = 1000 / e; px, ps = 60, 120; tit('F. Cruce por puente en tubería metálica', '1:25', 40, 180); lb = 6 * m
rec(s, px, ps, lb, 18, relleno=254); txt(s, 'Estructura del puente (esquemática)', (px + lb / 2, ps + 9), 3, A.MIDDLE_CENTER)
rec(s, px - 12, ps - 12, lb + 24, 60.3 / e, relleno=9); txt(s, 'Tubería galvanizada de 2" con cable ADSS en el interior', (px + 4, ps - 33), 3)
for k in range(4): u = px + k * 2 * m; rec(s, u - 1, ps - 13.5, 2, 13.5, relleno=30); txt(s, 'Abrazadera', (u, ps - 18), 2.6, A.CENTER)
for k in range(3): cota((px + k * 2 * m, ps + 18), (px + (k + 1) * 2 * m, ps + 18), e, 9)
txt(s, 'Una abrazadera cada 2 m (rubro R12). Cruces OB-15 (76 m) y OB-16 (88 m). La fijación la aprueba el GAD.', (40, ps - 41), 2.8)
y = notas(s, x, H - 24, ['Medidas en metros, salvo el bastidor (milímetros).', 'Alturas, reserva y vano: Resolución ARCOTEL-2026-0086.', 'Separación mínima bajo la red de baja tensión: 0.50 m.', 'Máximo por poste en redes nuevas: 2 cables de transporte', 'o distribución y 8 de acceso.', 'No se instalan cajas en postes con transformador.', 'Etiqueta de identificación en cada cable, mufa, caja NAP', 'y acometida.', 'Las alturas dibujadas de la red eléctrica son un ejemplo:', 'se miden en campo en cada poste.', 'Rige la norma más exigente entre ARCOTEL y CENTROSUR.'])

# --- L-09 red lógica ---
s, x = lamina(9, 'Topología lógica de la red', 'Sin escala')
txt(s, 'TOPOLOGÍA LÓGICA: DEL PROVEEDOR DE TRÁNSITO AL CLIENTE', (40, H - 26), 5, neg=True)


def caja(cx, cy, w, h, L, rell=254, disc=False):
    rec(s, cx - w / 2, cy - h / 2, w, h, relleno=rell)
    for i, t in enumerate(L): txt(s, t, (cx, cy + (len(L) - 1) * 3.2 - i * 6.4), 4 if i == 0 else 3.2, A.MIDDLE_CENTER, neg=i == 0)


def une(a, b, t='', disc=False):
    lin(s, a, b, lineweight=50, **({'linetype': 'DASHED', 'ltscale': 8} if disc else {}))
    if t:
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        for i, q in enumerate(t.split('|')): txt(s, q, (mx + (3 if a[0] == b[0] else 0), my + 3 + (len(t.split('|')) - 1 - i) * 5), 3, A.LEFT if a[0] == b[0] else A.CENTER)


rec(s, 190, 140, 300, 390, 'DETALLE_FINO'); txt(s, 'NODO PoP', (196, 520), 5, neg=True)
caja(95, 440, 90, 34, ['Tránsito IP 1', '5 a 10 Gbps, BGP']); caja(95, 330, 90, 34, ['Tránsito IP 2 o IXP', 'previsto, sin presupuesto'], 255)
caja(270, 385, 100, 50, ['Router de borde', 'BGP, OSPF, CGNAT', 'IPv4 + IPv6']); caja(270, 230, 100, 50, ['Servidor de gestión', 'RADIUS, DHCP, DNS', 'monitoreo y respaldos'])
caja(425, 440, 90, 40, ['OLT-1 XGS-PON', '16 puertos, fase 1']); caja(425, 330, 90, 40, ['OLT-2 XGS-PON', '16 puertos, fase 2'])
caja(570, 440, 80, 40, ['ODN', 'splitters 1:8 y 1:4']); caja(570, 330, 80, 40, ['ODN', 'splitters 1:8 y 1:4']); caja(570, 230, 80, 40, ['ONT Wi-Fi 6', '960 clientes'])
une((140, 440), (220, 398)); txt(s, '10 GbE', (148, 443), 3); une((140, 330), (220, 372), '', True); une((320, 398), (380, 440)); une((320, 372), (380, 330)); txt(s, 'SFP+ 10G', (330, 424), 3); txt(s, 'SFP+ 10G', (330, 340), 3); une((270, 360), (270, 255), 'VLAN 10')
une((470, 440), (530, 440), '16 PON'); une((470, 330), (530, 330), '16 PON'); une((570, 310), (570, 250), 'cable drop'); s.add_lwpolyline([(610, 440), (640, 440), (640, 230), (610, 230)], dxfattribs={'layer': 'DETALLE', 'lineweight': 50}); txt(s, 'cable drop', (637, 335), 3, A.MIDDLE_CENTER, rot=90)
y = 205; txt(s, 'SEGMENTACIÓN', (345, y), 4.5, neg=True)
for a, b in (('VLAN 10', 'Gestión de equipos'), ('VLAN 20', 'Internet residencial'), ('VLAN 30', 'PyME, con prioridad')): y -= 8; txt(s, a, (345, y), 3.6, neg=True); txt(s, b, (372, y), 3.6)
notas(s, x, H - 24, ['El segundo proveedor de tránsito no está en el presupuesto.', 'La ONT recibe IPv4 privada detrás de CGNAT', 'y un prefijo IPv6 propio.', 'No se usa MPLS: hay un solo nodo y un solo router.'])

if 'Layout1' in doc.layouts: doc.layouts.delete('Layout1')
os.makedirs(os.path.dirname(SAL), exist_ok=True); doc.saveas(SAL + '.dxf')
au = doc.audit(); print('errores DXF', len(au.errors), 'entidades', len(ms))
pdf = pymupdf.open(); cf = cfgm.Configuration(background_policy=cfgm.BackgroundPolicy.WHITE, lineweight_scaling=1.0, min_lineweight=.05)
for k in range(1, N + 1):
    l = doc.layouts.get('L-%02d' % k); b = pmb.PyMuPdfBackend(); Frontend(RenderContext(doc), b, config=cf).draw_layout(l)
    pdf.insert_pdf(pymupdf.open('pdf', b.get_pdf_bytes(dl.Page(W, H, dl.Units.mm, dl.Margins.all(0)), settings=dl.Settings(fit_page=False, scale=1))))
pdf.save(SAL + '.pdf', deflate=True, garbage=4); print('páginas', len(pdf), [round(v / 72 * 25.4) for v in pdf[0].rect[2:]])
