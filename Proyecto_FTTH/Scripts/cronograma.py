# Cronograma de implementación del ISP (CPM + Gantt) para el informe.
# Uso: uv run --no-project --with matplotlib python -I cronograma.py
# Salidas: Imgs/Gantt_Implementacion.png y datos/cronograma_tabla.tex
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

IMGS = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Informe/Informe_Final/CajamarcaNicolalde_Entregable1_PDPT/Imgs/'
DAT = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Scripts/datos/'

# id, nombre, grupo, duración (semanas), predecesoras [(id, desfase)], recursos
A = [
    ('A', 'Constitución de la compañía y RUC', 'Habilitación', 4, [], 'Gerente, abogado externo'),
    ('B', 'Registro SAI en ARCOTEL', 'Habilitación', 9, ['A'], 'Gerente, asesor regulatorio'),
    ('C', 'Registro ambiental en el SUIA', 'Habilitación', 2, ['A'], 'Asesor ambiental externo'),
    ('D', 'Levantamiento de campo fase 1 y observaciones', 'Ingeniería', 3, [], 'Jefe técnico, 2 técnicos'),
    ('E', 'Ajuste del diseño y planos de obra', 'Ingeniería', 2, ['D'], 'Jefe técnico'),
    ('F', 'Contrato de arriendo de postes (CENTROSUR)', 'Habilitación', 5, ['A', 'E'], 'Gerente, jefe técnico'),
    ('G', 'Permisos GAD y puente Santa Lucía', 'Habilitación', 7, ['A', 'E'], 'Jefe técnico, abogado externo'),
    ('H', 'Cotización y adjudicación (2 proveedores)', 'Adquisiciones', 3, ['A'], 'Gerente, jefe técnico'),
    ('I', 'Suministro de OLT, router de borde y servidores', 'Adquisiciones', 8, ['H'], 'Proveedor de equipos'),
    ('J', 'Suministro de cable ADSS, NAP, mufas y herrajes', 'Adquisiciones', 5, ['H'], 'Proveedor de materiales'),
    ('K', 'Contrato de tránsito IP mayorista (5 Gbps)', 'Habilitación', 4, ['A'], 'Gerente'),
    ('L', 'Adecuación del PoP (rack, energía, UPS)', 'Cabecera', 3, ['A'], 'Contratista eléctrico'),
    ('M', 'Instalación y configuración de OLT, router y gestión', 'Cabecera', 2, ['I', 'L'], 'Jefe técnico, integrador'),
    ('N', 'Tendido de troncal fase 1 (5.0 km)', 'Planta externa', 2, ['F', 'G', 'J'], 'Contratista: 1 cuadrilla'),
    ('O', 'Tendido de distribución fase 1 (14.4 km, 118 NAP)', 'Planta externa', 5, ['F', 'G', 'J'], 'Contratista: 2 cuadrillas'),
    ('P', 'Empalmes de mufas y mangas fase 1', 'Planta externa', 2, ['N', 'O'], 'Empalmador con fusionadora'),
    ('Q', 'Pruebas OTDR/OLTS y certificación fase 1', 'Pruebas', 2, ['P', 'M'], 'Jefe técnico, técnico OTDR'),
    ('R', 'Documentación as-built fase 1', 'Pruebas', 1, ['Q'], 'Jefe técnico'),
    ('S', 'Selección y capacitación del personal', 'Operación', 4, ['A'], 'Gerente'),
    ('T', 'Campaña de preventa', 'Operación', 6, ['B'], 'Ejecutivo comercial'),
    ('U', 'HITO: lanzamiento comercial (16 sectores)', 'Hito', 0, ['R', 'B', 'C', 'K', 'S', 'T'], '--'),
    ('V', 'Altas de clientes del año 1 (250)', 'Operación', 52, ['U'], 'Técnicos de instalación'),
    ('W', 'Permisos fase 2 y puente Max Uhle', 'Habilitación', 7, [('U', 30)], 'Jefe técnico, abogado externo'),
    ('X', 'Suministro fase 2 y 2.ª OLT', 'Adquisiciones', 5, [('U', 30)], 'Proveedores'),
    ('Y', 'Tendido fase 2 (5.8 km troncal, 14.7 km dist.)', 'Planta externa', 6, ['W', 'X'], 'Contratista: 3 cuadrillas'),
    ('Z', 'Empalmes, pruebas y as-built fase 2', 'Pruebas', 3, ['Y'], 'Jefe técnico, empalmador'),
    ('AA', 'HITO: 32 sectores en servicio', 'Hito', 0, ['Z'], '--'),
]
T = {a[0]: dict(nom=a[1], grp=a[2], d=a[3], pred=[p if isinstance(p, tuple) else (p, 0) for p in a[4]], rec=a[5]) for a in A}
orden = [a[0] for a in A]
for k in orden:  # pasada hacia adelante
    t = T[k]; t['es'] = max([T[p]['ef'] + lag for p, lag in t['pred']], default=0); t['ef'] = t['es'] + t['d']
fin = max(t['ef'] for t in T.values())
suc = {k: [] for k in orden}
for k in orden:
    for p, lag in T[k]['pred']: suc[p].append((k, lag))
for k in reversed(orden):  # pasada hacia atrás
    t = T[k]; t['lf'] = min([T[s]['ls'] - lag for s, lag in suc[k]], default=fin); t['ls'] = t['lf'] - t['d']
    t['h'] = t['ls'] - t['es']
crit = [k for k in orden if T[k]['h'] == 0]
lanz = T['U']['es']
print('Lanzamiento en semana', lanz, '| fin', fin, '| ruta crítica:', crit)
print('32 sectores en semana', T['AA']['es'], '=', T['AA']['es'] - lanz, 'semanas tras el lanzamiento')

# --- Gantt ---
COL = {'Habilitación': '#7b5ea7', 'Ingeniería': '#3a7dbf', 'Adquisiciones': '#d08a2e', 'Cabecera': '#5b9e5b',
       'Planta externa': '#2e8b8b', 'Pruebas': '#8c6d4f', 'Operación': '#9a9a9a'}
fig, ax = plt.subplots(figsize=(13, 9.2))
n = len(orden)
for i, k in enumerate(orden):
    t = T[k]; y = n - 1 - i
    if t['d'] == 0:
        ax.plot(t['es'], y, marker='D', ms=10, color='black', zorder=4)
        ax.text(t['es'] + 0.8, y, 'semana %d' % t['es'], va='center', fontsize=8.5, fontweight='bold')
        continue
    cr = t['h'] == 0 and k != 'V'
    ax.barh(y, t['d'], left=t['es'], height=0.62, color=COL[t['grp']], edgecolor='#c00000' if cr else 'none',
            linewidth=2.2 if cr else 0, zorder=3)
    if t['h'] > 0 and k not in ('V',):
        ax.barh(y, t['h'], left=t['ef'], height=0.18, color='#cccccc', zorder=2)
ax.set_yticks(range(n)); ax.set_yticklabels(['%s  %s' % (k, T[k]['nom']) for k in reversed(orden)], fontsize=8.8)
ax.set_xlim(0, fin + 2); ax.set_ylim(-0.8, n - 0.2)
ax.set_xticks(range(0, fin + 3, 4)); ax.set_xlabel('Semanas desde el inicio del proyecto de implementación')
ax.grid(axis='x', color='#e3e3e3', zorder=0)
ax.axvline(lanz, color='black', lw=0.8, ls='--', zorder=1)
ax.axvline(lanz + 52, color='#888888', lw=0.8, ls=':', zorder=1)
ax.text(lanz + 52.3, n - 0.6, 'inicio del año 2\nde operación', fontsize=8, color='#555555', va='top')
for s in ['top', 'right']: ax.spines[s].set_visible(False)
h = [Patch(color=c, label=g) for g, c in COL.items()]
h += [Patch(facecolor='white', edgecolor='#c00000', linewidth=2, label='Ruta crítica'),
      Patch(color='#cccccc', label='Holgura'), Line2D([], [], marker='D', color='black', ls='', label='Hito')]
ax.legend(handles=h, loc='lower left', bbox_to_anchor=(0.31, 0.03), fontsize=8.5, ncol=2, frameon=True)
plt.tight_layout(); plt.savefig(IMGS + 'Gantt_Implementacion.png', dpi=200); plt.close()

# --- Tabla LaTeX ---
filas = []
for k in orden:
    t = T[k]
    pr = ', '.join(p + ('+%d' % lag if lag else '') for p, lag in t['pred']) or '--'
    nom = t['nom'].replace('HITO: ', '\\textbf{Hito:} ')
    if t['h'] == 0 and k != 'V': nom = '\\textbf{%s}' % nom if t['d'] else nom
    hol = '--' if k == 'V' else str(t['h'])
    filas.append('%s & %s & %d & %s & %d & %d & %s & %s \\\\' % (k, nom, t['d'], pr, t['es'], t['ef'], hol, t['rec']))
open(DAT + 'cronograma_tabla.tex', 'w').write('\n'.join(filas) + '\n')
print('\n'.join(filas))
