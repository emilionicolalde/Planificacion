# Organigrama de operación del ISP para el informe.
# Uso: uv run --no-project --with matplotlib python -I organigrama.py
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

IMGS = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Informe/Informe_Final/CajamarcaNicolalde_Entregable1_PDPT/Imgs/'
W, H = 2.35, 0.95
C = {'dir': '#1f3b5c', 'tec': '#2e7d7d', 'com': '#b5651d', 'adm': '#5b5b8f', 'ext': '#ffffff'}

# clave: (x, y, título, plantilla año 1 / año 3, color)
N = {
    'GG': (5.0, 6.1, 'Gerente General', '1 / 1', 'dir'),
    'JT': (1.3, 4.3, 'Jefe Técnico y de Red', '1 / 1', 'tec'),
    'CC': (7.25, 4.3, 'Coordinador Comercial\ny de Atención al Cliente', '1 / 1', 'com'),
    'AA': (10.3, 4.3, 'Asistente Administrativo\ny Financiero', '1 / 1', 'adm'),
    'NOC': (0.0, 2.4, 'Técnico de NOC\ny soporte nivel 2', '0 / 1', 'tec'),
    'TI': (2.6, 2.4, 'Técnicos de instalación\ny mantenimiento', '2 / 4', 'tec'),
    'EV': (5.9, 2.4, 'Ejecutivo de ventas', '0 / 1', 'com'),
    'AC': (8.6, 2.4, 'Agentes de atención\ny soporte nivel 1', '1 / 2', 'com'),
}
EXT = {
    'CO': (10.3, 6.55, 'Contador (externo)'),
    'AL': (10.3, 5.75, 'Asesor legal y regulatorio\n(externo)'),
    'CP': (0.6, 6.1, 'Contratistas de planta\nexterna (por obra)'),
}
fig, ax = plt.subplots(figsize=(12.5, 6.2)); ax.set_xlim(-1.4, 11.6); ax.set_ylim(1.1, 7.1); ax.axis('off')


def caja(x, y, t, sub, col, w=W, h=H, ext=False):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0.03,rounding_size=0.08',
                                fc='white' if ext else C[col], ec='#555555' if ext else 'none',
                                ls='--' if ext else '-', lw=1.2, zorder=3))
    tc = '#333333' if ext else 'white'
    if sub:
        ax.text(x, y + 0.13, t, ha='center', va='center', fontsize=9.6, color=tc, fontweight='bold', zorder=4)
        ax.text(x, y - 0.32, 'Año 1 / Año 3: ' + sub, ha='center', va='center', fontsize=8.2, color=tc, zorder=4)
    else:
        ax.text(x, y, t, ha='center', va='center', fontsize=8.8, color=tc, style='italic', zorder=4)


def linea(a, b):
    xa, ya = N[a][:2]; xb, yb = N[b][:2]; ym = (ya - H / 2 + yb + H / 2) / 2
    ax.plot([xa, xa, xb, xb], [ya - H / 2, ym, ym, yb + H / 2], color='#444444', lw=1.3, zorder=1)


for k, (x, y, t, s, c) in N.items(): caja(x, y, t, s, c)
for k, (x, y, t) in EXT.items(): caja(x, y, t, None, None, w=2.4, h=0.62, ext=True)
for a, b in [('GG', 'JT'), ('GG', 'CC'), ('GG', 'AA'), ('JT', 'NOC'), ('JT', 'TI'), ('CC', 'EV'), ('CC', 'AC')]: linea(a, b)
xb = 8.6
ax.plot([N['GG'][0] + W / 2, xb], [6.1, 6.1], color='#777777', ls='--', lw=1)
ax.plot([xb, xb], [EXT['CO'][1], EXT['AL'][1]], color='#777777', ls='--', lw=1)
for k in ['CO', 'AL']: ax.plot([xb, EXT[k][0] - 1.2], [EXT[k][1]] * 2, color='#777777', ls='--', lw=1)
ax.plot([N['GG'][0] - W / 2, EXT['CP'][0] + 1.2], [6.1, 6.1], color='#777777', ls='--', lw=1)
ax.text(5.0, 1.3, 'Personal de planta: 7 en el año 1 (250 clientes) y 12 en el año 3 (1,000 clientes). '
        'Línea discontinua: servicios externos.', ha='center', fontsize=8.8, color='#444444')
plt.tight_layout(); plt.savefig(IMGS + 'Organigrama_ISP.png', dpi=200); plt.close()
print('ok')
