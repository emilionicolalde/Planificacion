# Esquemas explicativos del informe y de la presentación (división óptica, presupuesto óptico, topología, fases y alta de clientes).
# Uso: uv run --no-project --with matplotlib python -I esquemas.py
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Polygon

IMGS = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Informe/Informe_Final/CajamarcaNicolalde_Entregable1_PDPT/Imgs/'
AZ, VE, NA, MO, GR, TX = '#1f3b5c', '#2e7d7d', '#b5651d', '#5b5b8f', '#8a8f98', '#222222'


def lienzo(w, h, X, Y):
    f, a = plt.subplots(figsize=(w, h)); a.set_xlim(0, X); a.set_ylim(0, Y); a.axis('off')
    f.subplots_adjust(0, 0, 1, 1); return f, a


def caja(a, x, y, w, h, t, c=AZ, fs=11, tc='white', borde=None, ls='-', peso='bold'):
    a.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0,rounding_size=0.09', fc=c, ec=borde or c, ls=ls, lw=1.4, zorder=3))
    a.text(x, y, t, ha='center', va='center', fontsize=fs, color=tc, fontweight=peso, zorder=4, linespacing=1.25)


def splitter(a, x, y, w, h, t, c):
    a.add_patch(Polygon([(x - w / 2, y - h * .22), (x - w / 2, y + h * .22), (x + w / 2, y + h / 2), (x + w / 2, y - h / 2)], fc=c, ec=c, zorder=3))
    a.text(x + w * .06, y, t, ha='center', va='center', fontsize=12, color='white', fontweight='bold', zorder=4)


def linea(a, xs, ys, c=GR, lw=1.8, ls='-'): a.plot(xs, ys, color=c, lw=lw, ls=ls, zorder=1, solid_capstyle='round')
def flecha(a, p, q, c=GR, ls='-', st='-|>'): a.annotate('', q, p, arrowprops=dict(arrowstyle=st, color=c, lw=1.8, ls=ls, shrinkA=0, shrinkB=0), zorder=2)
def txt(a, x, y, t, fs=10.5, c=TX, ha='center', **k): a.text(x, y, t, ha=ha, va=k.pop('va', 'center'), fontsize=fs, color=c, zorder=5, linespacing=1.3, **k)
def guardar(f, n): f.savefig(IMGS + n, dpi=220, facecolor='white'); plt.close(f); print('ok', n)


# ---------------- división óptica: un puerto PON completo ----------------
f, a = lienzo(12.6, 6.6, 12.6, 6.6)
for x, t in ((1.0, 'Nodo PoP'), (4.0, 'Primer nivel'), (7.35, 'Segundo nivel'), (11.1, 'Clientes')): txt(a, x, 6.32, t, 13, AZ, fontweight='bold')
yc = 3.75
caja(a, 1.0, yc, 1.5, 1.15, 'OLT\n1 puerto PON', AZ, 11.5)
linea(a, [1.75, 3.4], [yc, yc], AZ, 3); txt(a, 2.58, yc + .3, 'troncal: 1 hilo', 10); txt(a, 2.58, yc - .32, '+ 1 de reserva', 9.5, GR)
splitter(a, 4.0, yc, 1.2, 1.9, '1:8', VE); txt(a, 4.0, yc - 1.38, 'en la mufa\ndel sector', 10.5)
ys = [5.85 - i * .6 for i in range(8)]
for i, y in enumerate(ys):
    linea(a, [4.6, 5.5, 6.75], [yc + (y - yc) * .4, y, y], VE)
    caja(a, 7.35, y, 1.2, .42, 'NAP %d · 1:4' % (i + 1), NA if i == 2 else '#d9a77c', 9.8)
txt(a, 5.95, ys[0] + .17, 'distribución', 9.5)
y3 = ys[2]
for j in range(4):
    y = y3 + .81 - j * .54
    linea(a, [7.95, 8.9, 10.3], [y3 + (y - y3) * .25, y, y], NA); caja(a, 11.1, y, 1.6, .4, 'Cliente %d (ONT)' % (j + 1), MO, 9.8)
txt(a, 9.6, y3 + 1.0, 'acometida', 9.5)
txt(a, 10.35, 2.75, 'Las otras 7 cajas se dividen igual:', 10.5); txt(a, 10.35, 2.4, '8 cajas × 4 clientes = 32 clientes por puerto', 11, AZ, fontweight='bold')
a.add_patch(Rectangle((.25, .2), 12.1, .95, fc='#eef2f6', ec='none'))
for x, n, t in ((1.45, '32', 'puertos PON\n(2 OLT de 16)'), (3.9, '32', 'mufas con\nsplitter 1:8'), (6.55, '240', 'cajas NAP con\nsplitter 1:4'), (9.15, '960', 'clientes en\nla red'),):
    txt(a, x - .12, .675, n, 20, AZ, ha='right', fontweight='bold'); txt(a, x, .675, t, 9.8, ha='left')
txt(a, 11.35, .675, '20 sectores con 8 cajas\n8 con 7 y 4 con 6', 9.2, '#555555')
guardar(f, 'Esquema_Division_Optica.png')

# ---------------- presupuesto óptico ----------------
f, a = plt.subplots(figsize=(11, 3.7)); x = 0
for v, t, c in ((.7175, 'Fibra\n2.05 km', GR), (10.5, 'Splitter 1:8', VE), (7.2, 'Splitter 1:4', NA), (2.0, '4 conectores', MO), (1.1, '11 empalmes', '#7a9cc6'), (3.0, 'Margen de\nreserva', '#c9ced6')):
    a.barh(0, v, left=x, height=.55, color=c, edgecolor='white', lw=1.5); m = x + v / 2
    dentro = v > 2.5; oscuro = c == '#c9ced6'
    a.text(m, 0, '%.1f' % v, ha='center', va='center', color=TX if oscuro else 'white', fontsize=12 if v > 1 else 9.5, fontweight='bold')
    a.text(m, -.32 if 'empalmes' in t else .36, t, ha='center', va='top' if 'empalmes' in t else 'bottom', fontsize=10.5, color=TX); x += v
a.barh(0, 29 - x, left=x, height=.55, color='white', edgecolor=VE, hatch='///', lw=1.2); a.text((x + 29) / 2, 0, '4.5 dB', ha='center', va='center', fontsize=12, fontweight='bold', color=VE, bbox=dict(fc='white', ec='none', pad=2))
a.text((x + 29) / 2, .36, 'Holgura', ha='center', va='bottom', fontsize=10.5)
a.plot([29, 29], [-.48, .5], color='#b00020', lw=2.4); a.text(29, -.55, 'Límite N1\n29 dB', ha='center', va='top', color='#b00020', fontsize=11, fontweight='bold')
a.plot([x, x], [-.48, .3], color=AZ, lw=1.6, ls='--'); a.text(x, -.55, 'Peor enlace\n24.5 dB', ha='center', va='top', color=AZ, fontsize=11, fontweight='bold')
a.set_xlim(-.6, 30.8); a.set_ylim(-1.15, .95); a.axis('off'); a.text(0, -.55, 'Pérdidas en dB', ha='left', va='top', fontsize=10.5, color='#555555')
f.tight_layout(pad=.3); guardar(f, 'Esquema_Presupuesto_Optico.png')

# ---------------- topología lógica ----------------
f, a = lienzo(12.6, 6.0, 12.6, 6.0)
a.add_patch(FancyBboxPatch((2.65, .75), 5.0, 4.75, boxstyle='round,pad=0,rounding_size=0.15', fc='#f3f6f9', ec='#b9c4d0', lw=1.2)); txt(a, 5.15, 5.22, 'Nodo PoP', 12.5, AZ, fontweight='bold')
caja(a, 1.15, 3.6, 1.8, .95, 'Internet\n(tránsito IP)', GR, 11); caja(a, 1.15, 1.75, 1.8, .95, '2.º proveedor\n(por contratar)', 'white', 10.5, '#555555', GR, '--')
caja(a, 3.95, 3.6, 1.95, 1.3, 'Router de borde\nBGP · CGNAT\nIPv4 e IPv6', AZ, 10.5)
flecha(a, (2.05, 3.6), (2.97, 3.6), AZ, st='<|-|>'); txt(a, 2.32, 4.05, '5 a 10\nGbps', 9.5); linea(a, [2.05, 3.5, 3.5], [1.75, 1.75, 2.95], GR, 1.6, '--')
caja(a, 4.95, 1.5, 2.3, .95, 'Servidor de gestión\nRADIUS · DHCP · DNS\nmonitoreo', VE, 9.8); linea(a, [4.4, 4.4], [2.95, 1.98], VE)
caja(a, 6.65, 4.3, 1.55, .85, 'OLT 1\nPON01 a PON16', AZ, 9.8); caja(a, 6.65, 2.9, 1.55, .85, 'OLT 2\nPON17 a PON32', AZ, 9.8)
for y in (4.3, 2.9): linea(a, [4.92, 5.4, 5.87], [3.6, y, y], AZ, 2.2)
txt(a, 5.4, 3.6, '10 G', 9.5)
splitter(a, 8.75, 3.6, 1.0, 1.7, '1:32', VE); txt(a, 8.75, 2.45, 'Red óptica\npasiva', 10.5)
for y in (4.3, 2.9): linea(a, [7.42, 8.25], [y, 3.6 + (y - 3.6) * .35], VE)
for y, t, c in ((4.75, 'Hogar\nONT + Wi-Fi 6', MO), (2.95, 'PyME\nONT + IP fija', NA)):
    linea(a, [9.25, 10.35], [3.6 + (y - 3.6) * .35, y], GR); caja(a, 11.25, y, 1.8, .95, t, c, 10.5)
txt(a, 11.25, 4.0, 'VLAN 20: internet', 10.5, MO, fontweight='bold'); txt(a, 11.25, 2.2, 'VLAN 30: con prioridad', 10.5, NA, fontweight='bold')
txt(a, 10.2, 1.15, 'VLAN 10: gestión de OLT, ONT y switches.\nSolo la usa el NOC, separada de los clientes.', 10.5, VE)
guardar(f, 'Esquema_Topologia.png')

# ---------------- fases y capacidad ----------------
f, a = lienzo(12.6, 4.6, 12.6, 4.6)
linea(a, [.6, 12.0], [2.3, 2.3], '#b9c4d0', 5)
for x, s, t1, t2, c in ((1.3, 'Semana 0', 'Aprobación', 'Trámites, compras\ny levantamiento', GR), (4.1, 'Semana 22', 'Lanzamiento', '16 sectores · 118 cajas\n472 puertos de cliente', AZ),
                        (7.2, 'Semanas 52 a 68', 'Fase 2', '32 sectores · 240 cajas\n960 puertos de cliente', VE), (10.7, 'Año 4 de operación', 'Ampliación', 'segundo splitter en las cajas\nllenas, sin tender cable', NA)):
    a.scatter([x], [2.3], s=230, color=c, zorder=4, edgecolor='white', lw=2); txt(a, x, 2.8, s, 11.5, c, fontweight='bold')
    caja(a, x, 3.5, 2.3, .62, t1, c, 12.5); txt(a, x, 1.65, t2, 10.5)
a.add_patch(Rectangle((.25, .2), 12.1, .75, fc='#eef2f6', ec='none'))
txt(a, .5, .575, 'Clientes al cierre de cada año de operación:', 10.5, ha='left')
for x, t in ((5.6, 'año 1: 250'), (7.7, 'año 2: 600'), (9.8, 'año 3: 960')): txt(a, x, .575, t, 11.5, AZ, fontweight='bold')
guardar(f, 'Esquema_Fases.png')

# ---------------- alta de un cliente ----------------
f, a = lienzo(12.6, 3.9, 12.6, 3.9)
P = [('Cobertura', '¿hay puerto libre\nen la caja NAP?', 'Ventas', NA), ('Contrato', 'firma digital y\ndatos personales', 'Ventas', NA), ('Agenda', 'instalación en\n72 horas hábiles', 'Atención', NA),
     ('Instalación', 'acometida, ONT\ny VLAN del plan', 'Técnicos y NOC', VE), ('Aceptación', 'potencia a ±2 dB\nde lo calculado', 'Técnicos', VE), ('Registro', 'caja, puerto y\npotencia medida', 'NOC', AZ), ('Verificación', 'llamada a\nlos 7 días', 'Atención', NA)]
for i, (t, d, r, c) in enumerate(P):
    x = 1.0 + i * 1.765; caja(a, x, 2.75, 1.5, .8, t, c, 11); txt(a, x, 1.85, d, 9.8); txt(a, x, 3.42, r, 10, c, fontweight='bold')
    if i < 6: flecha(a, (x + .76, 2.75), (x + 1.0, 2.75), GR)
x = 1.0 + 4 * 1.765; linea(a, [x, x, x - 1.765, x - 1.765], [1.5, .75, .75, .95], '#b00020', 1.6, '--'); flecha(a, (x - 1.765, .95), (x - 1.765, 1.5), '#b00020')
txt(a, x - .88, .45, 'si la potencia no cumple, se revisa la acometida', 10, '#b00020')
guardar(f, 'Esquema_Alta_Cliente.png')

# ---------------- ilustraciones de equipos sin foto de licencia libre ----------------
from matplotlib.patches import Circle, Ellipse
f, a = lienzo(12.6, 6.3, 12.6, 6.3)
R = lambda x, y, w, h, fc, ec='#333333', r=.05, lw=1.2, z=3: a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=%s' % r, fc=fc, ec=ec, lw=lw, zorder=z))
C = lambda x, y, r, fc, ec='#333333', z=5: a.add_patch(Circle((x, y), r, fc=fc, ec=ec, lw=1, zorder=z))
FIB = ['#1f77b4', '#ff7f0e', '#2ca02c', '#8c564b', '#7f7f7f', '#eeeeee', '#d62728', '#222222', '#e6c700', '#9467bd', '#ff9ec4', '#5fd3d3']
def rot(x, y, t, d): txt(a, x, y, t, 12.5, AZ, fontweight='bold'); txt(a, x, y - .36, d, 9.8, '#444444', va='top')
# OLT
R(.3, 4.75, 3.7, .75, '#2b3440', r=.03)
for i in range(16): R(.5 + (i % 8) * .27, 5.14 if i < 8 else 4.86, .21, .21, '#9fb3c8', '#111111', .01, .8, 4)
for i in range(5): R(2.85 + i * .2, 4.98, .15, .3, '#d8dee6', '#111111', .01, .8, 4)
C(3.9, 5.35, .03, '#5bd75b'); txt(a, 1.55, 5.66, '16 puertos PON', 9, '#555555'); txt(a, 3.3, 5.66, 'subida', 9, '#555555')
rot(2.15, 4.35, 'OLT', 'V-SOL V3600G2-R\nuna por cada 16 sectores')
# Splitter
R(5.5, 4.85, 1.5, .42, '#dfe5ec'); txt(a, 6.25, 5.06, '1:8', 11, AZ, fontweight='bold')
linea(a, [4.7, 5.5], [5.06, 5.06], '#e6c700', 2.6)
for i in range(8): linea(a, [7.0, 7.35, 7.9], [4.92 + i * .04, 4.62 + i * .126, 4.62 + i * .126], FIB[i] if i != 5 else '#bbbbbb', 1.8)
rot(6.3, 4.35, 'Splitter PLC', 'sin energía; 1:8 en la mufa\ny 1:4 en la caja NAP')
# ONT
R(9.6, 4.65, 1.9, .95, '#fafafa', '#999999', .12)
for x in (9.85, 11.25): linea(a, [x, x + (-.12 if x < 10 else .12)], [5.6, 6.12], '#888888', 5)
for i in range(4): C(10.0 + i * .2, 5.32, .035, '#5bd75b' if i < 3 else '#cccccc')
for i in range(4): R(9.95 + i * .32, 4.8, .24, .2, '#3b6ea5' if i == 0 else '#e6c700', '#555555', .01, .8, 4)
rot(10.55, 4.35, 'ONT', 'V-SOL HG3110AX\nWi-Fi 6 y puerto de 2.5 Gbps')
# Caja NAP
R(1.25, 1.35, 1.8, 1.65, '#34383e', r=.1); R(1.38, 1.5, 1.54, 1.38, '#f2f4f7', r=.05, z=4)
for i, y in enumerate((2.5, 2.1)):
    a.add_patch(FancyBboxPatch((1.5, y), .5, .24, boxstyle='round,pad=0,rounding_size=0.03', fc=NA if i == 0 else 'white', ec=NA, ls='-' if i == 0 else '--', lw=1.3, zorder=5)); txt(a, 1.75, y + .12, '1:4', 9, 'white' if i == 0 else NA)
for i in range(8): R(1.47 + i * .175, 1.6, .13, .26, '#2ca02c' if i < 4 else '#c9d3c9', '#333333', .01, .7, 5)
txt(a, 2.45, 2.62, 'instalado', 8.6); txt(a, 2.45, 2.22, 'ampliación', 8.6)
rot(2.15, .98, 'Caja NAP', 'FiberHome FDP-420E-8\n8 salidas SC/APC, en poste')
# Mufa
a.add_patch(Ellipse((6.3, 2.75), 1.1, .75, fc='#2f343a', ec='#222222', zorder=3)); R(5.75, 1.75, 1.1, 1.05, '#2f343a', '#2f343a', .02); R(5.62, 1.6, 1.36, .2, '#50565e', r=.04, z=4)
for i in range(4): linea(a, [5.9 + i * .27] * 2, [1.6, 1.25], '#111111', 6)
rot(6.3, .98, 'Mufa de sector', 'LinkedPRO LP-SCV-48\naloja el splitter 1:8')
# Cable
C(10.55, 2.2, .82, '#1b1b1b', '#000000', 3); C(10.55, 2.2, .7, '#f0d774', '#caa93a', 4); C(10.55, 2.2, .58, 'white', '#999999', 5); C(10.55, 2.2, .15, '#777777', z=6)
import math
for i in range(6): C(10.55 + .36 * math.cos(math.pi / 3 * i), 2.2 + .36 * math.sin(math.pi / 3 * i), .16, FIB[i], z=6)
for y, t, r in ((2.85, 'cubierta', .76), (2.35, 'aramida', .64), (1.75, 'tubos con fibra', .4)):
    linea(a, [10.55 + r * .8, 11.45], [2.2 + (y - 2.2) * .55, y], '#777777', 1); txt(a, 11.5, y, t, 9, ha='left')
rot(10.55, .98, 'Cable ADSS', 'Corning, 12 a 96 hilos\nautosoportado, sin metal')
guardar(f, 'Ilustracion_Equipos.png')
