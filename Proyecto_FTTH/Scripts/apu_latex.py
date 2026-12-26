# Lee el libro de APU (recalculado con LibreOffice) y genera las tablas LaTeX del informe.
# Uso: uv run --no-project --with openpyxl python -I apu_latex.py
# Salidas en Scripts/datos/: apu_resumen.tex, apu_presupuesto.tex, apu_volumenes.tex, apu_anexo.tex, apu_valorado.tex
import subprocess, tempfile, os
import openpyxl

XL = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Presupuesto/APU_Presupuesto_FTTH.xlsx'
DAT = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Scripts/datos/'
tmp = tempfile.mkdtemp()
subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', tmp, XL], check=True, capture_output=True)
wb = openpyxl.load_workbook(os.path.join(tmp, os.path.basename(XL)), data_only=True)


def n(x, d=2):
    s = f'{x:,.{d}f}'
    return s


def esc(t):
    return str(t).replace('%', '\\%').replace('&', '\\&').replace('#', '\\#').replace('"', "''")


# --- resumen de APU y anexo ---
res, anexo = [], []
cods = ['R%02d' % i for i in range(1, 19)]
for c in cods:
    ws = wb[c]
    desc = ws['A2'].value.split(': ', 1)[1]; uni = ws['A3'].value.split(': ', 1)[1]
    rows = list(ws.iter_rows(min_row=6, values_only=True))
    sub = {}
    for r in rows:
        if r[0] and str(r[0]).startswith('Subtotal materiales'): sub['M'] = r[4]
        if r[0] and str(r[0]).startswith('Subtotal mano'): sub['MO'] = r[4]
        if r[0] and str(r[0]).startswith('Subtotal equipos'): sub['EQ'] = r[4]
        if r[0] and str(r[0]).startswith('COSTO DIRECTO'): sub['CD'] = r[4]
        if r[0] and str(r[0]).startswith('PRECIO UNITARIO'): sub['PU'] = r[4]
        if r[0] and str(r[0]).startswith('Indirectos'): sub['CIp'] = r[3]; sub['CI'] = r[4]
        if r[0] and str(r[0]).startswith('Utilidad'): sub['Up'] = r[3]; sub['U'] = r[4]
    res.append('%s & %s & %s & %s & %s & %s & %s & %s \\\\' % (c, esc(desc), esc(uni), n(sub['M']), n(sub['MO']), n(sub['EQ']), n(sub['CD']), n(sub['PU'])))
    # anexo: tabla completa
    L = ['\\begin{apu}', '\\begin{tabularx}{\\linewidth}{>{\\raggedright\\arraybackslash}Xrrrr}', '\\toprule']
    sec = None
    for r in rows:
        a = r[0]
        if a is None: continue
        a = str(a)
        if a.startswith(('A. MATERIALES', 'B. MANO', 'C. EQUIPOS')):
            hdr = {'A': ('Un.', 'Cant.', 'Precio', 'Total'), 'B': ('N.º', 'USD/h', 'h/u', 'Total'), 'C': ('N.º', 'USD/h', 'h/u', 'Total')}[a[0]]
            if sec: L.append('\\midrule')
            L.append('\\mbox{\\textbf{%s}} & \\textbf{%s} & \\textbf{%s} & \\textbf{%s} & \\textbf{%s} \\\\' % ((esc(a.split(',')[0]),) + hdr)); sec = a[0]
            continue
        if a.startswith('Subtotal'):
            L.append('\\multicolumn{4}{l}{\\textit{%s}} & \\textit{%s} \\\\' % (esc(a), n(r[4], 4))); continue
        if a.startswith(('COSTO DIRECTO', 'Indirectos', 'Utilidad', 'PRECIO UNITARIO', 'Material de cable')):
            if a.startswith('COSTO DIRECTO'): L.append('\\midrule')
            if a.startswith('Material de cable'): continue
            pct = '' if r[3] in (None, '') else '%.0f\\%%' % (100 * r[3])
            val = n(r[4], 2) if a.startswith('PRECIO') else n(r[4], 4)
            fmt = '\\textbf{%s}' if a.startswith(('COSTO', 'PRECIO')) else '%s'
            L.append(('\\multicolumn{3}{l}{%s} & %s & %s \\\\' % (esc(a), pct, val)) if pct else ('\\multicolumn{4}{l}{%s} & %s \\\\' % (fmt % esc(a.replace('CD = M + MO + EQ', 'CD')), fmt % val))); continue
        if sec == 'A':
            L.append('%s & %s & %s & %s & %s \\\\' % (esc(a), esc(r[1]), n(r[2], 4), n(r[3]), n(r[4], 4)))
        elif sec in 'BC':
            if a.startswith('Herramienta menor'):
                L.append('\\multicolumn{3}{l}{%s} & %.0f\\%% & %s \\\\' % (esc(a), 100 * r[2], n(r[4], 4)))
            else:
                L.append('%s & %s & %s & %s & %s \\\\' % (esc(a), r[1], n(r[2]), n(r[3], 4), n(r[4], 4)))
    L += ['\\bottomrule', '\\end{tabularx}', '\\caption{APU %s: %s. Unidad: %s.}' % (c, esc(desc), esc(uni)),
          '\\label{tab:apu_%s}' % c.lower(), '\\end{apu}', '']
    anexo.append('\n'.join(L))
open(DAT + 'apu_resumen.tex', 'w').write('\n'.join(res) + '\n')
open(DAT + 'apu_anexo.tex', 'w').write('% Generado por Scripts/apu_latex.py: no editar a mano\n\\begin{multicols}{2}\n' + '\n'.join(anexo).strip() + '\n\\end{multicols}\n')  # copiar como anexo_apu.tex junto a main.tex

# --- presupuesto ---
ws = wb['Presupuesto']; pre = []
for r in ws.iter_rows(min_row=4, values_only=True):
    a, b = r[0], r[1]
    if a in ('PLANTA EXTERNA', 'CABECERA (NODO PoP)'):
        pre.append('\\multicolumn{6}{l}{\\textbf{%s}} \\\\' % ('Planta externa' if a == 'PLANTA EXTERNA' else 'Cabecera (Nodo PoP)'))
    elif a and str(a).startswith('R') and len(str(a)) == 3 and r[6] is not None and b and 'acometida' not in b:
        pre.append('%s & %s & %s & %s & %s & %s \\\\' % (a, esc(b), esc(r[2]), n(r[3]), n(r[6], 0), n(r[7], 0)))
    elif b and str(b).startswith(('Subtotal', 'SUBTOTAL', 'IVA', 'TOTAL', 'Contingencia')):
        lab = {'IVA': 'IVA (15\\%)'}.get(b, b[0] + b[1:].lower() if b.isupper() else b)
        lab = lab.replace(' % ', '\\% ').replace('(nodo pop)', '(Nodo PoP)').replace('iva', 'IVA')
        bold = b.isupper()
        f = (lambda s: '\\textbf{%s}' % s) if bold else (lambda s: s)
        if b.startswith(('SUBTOTAL',)): pre.append('\\midrule')
        pre.append('\\multicolumn{4}{l}{%s} & %s & %s \\\\' % (f(lab), f(n(r[6], 0)), f(n(r[7], 0))))
    elif a == 'R18' and r[4] in (1, 2, 3):
        pass
open(DAT + 'apu_presupuesto.tex', 'w').write('\n'.join(pre) + '\n')

# --- volúmenes ---
ws = wb['Cantidades']; vol = []
for r in ws.iter_rows(min_row=5, max_row=21, values_only=True):
    if r[0] and str(r[0]).startswith('R'):
        vol.append('%s & %s & %s & %s & %s & %s \\\\' % (r[0], esc(r[1]), esc(r[2]), n(r[3], 0), n(r[4], 0), n(r[3] + r[4], 0)))
open(DAT + 'apu_volumenes.tex', 'w').write('\n'.join(vol) + '\n')

# --- cronograma valorado (periodos con monto) ---
ws = wb['Cronograma_valorado']; rows = list(ws.iter_rows(values_only=True))
hdr = rows[3]; tot = [r for r in rows if r[2] == 'Total del periodo'][0]; acu = [r for r in rows if r[2] == 'Acumulado'][0]
val = []
for j in range(4, len(hdr)):
    if tot[j] and tot[j] > 0.5:
        p, s = hdr[j].split('\n')
        val.append('%s & %s & %s & %s & %.1f\\%% \\\\' % (p, s.replace('S', '').replace('-', '--'), n(tot[j], 0), n(acu[j], 0), 100 * acu[j] / tot[3]))
open(DAT + 'apu_valorado.tex', 'w').write('\n'.join(val) + '\n')
fp = wb['Formula_polinomica']
print('coef', [(fp.cell(i, 2).value, fp.cell(i, 4).value) for i in range(5, 9)])
print('R18', wb['Resumen']['B10'].value, 'total', wb['Resumen']['D7'].value)
print(open(DAT + 'apu_presupuesto.tex').read()); print(open(DAT + 'apu_valorado.tex').read())
