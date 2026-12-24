# Evaluación financiera del ISP FTTH: flujo de caja a 10 años, VAN, TIR, recuperación y sensibilidad.
# Uso: uv run --no-project --with openpyxl --with matplotlib python -I rentabilidad.py
# Salidas: Presupuesto/Rentabilidad_FTTH.xlsx (con fórmulas), Imgs/Flujo_Caja.png, Scripts/datos/rent_*.tex
import os, subprocess, tempfile, copy
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as L
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BASE = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/'
XL = BASE + 'Presupuesto/Rentabilidad_FTTH.xlsx'
DAT = BASE + 'Scripts/datos/'
IMG = BASE + 'Informe/Informe_Final/CajamarcaNicolalde_Entregable1_PDPT/Imgs/Flujo_Caja.png'
N = 10
SAL = dict(GG=('Gerente General', 1200), JT=('Jefe Técnico', 1000), CC=('Coordinador Comercial', 800),
           AA=('Asistente Administrativo-Contable', 600), NOC=('Operador NOC', 700), TI=('Técnico instalador', 550),
           EV=('Ejecutivo de ventas', 500), AC=('Agente de atención al cliente', 482))
# dotación por año de operación 1..3 (desde el 3 se mantiene)
DOT_ORG = {1: dict(GG=1, JT=1, CC=1, AA=1, TI=2, AC=1), 2: dict(GG=1, JT=1, CC=1, AA=1, NOC=1, TI=3, EV=1, AC=1),
           3: dict(GG=1, JT=1, CC=1, AA=1, NOC=1, TI=4, EV=1, AC=2)}
DOT_ADJ = {1: dict(GG=1, JT=1, AA=1, TI=2, AC=1), 2: dict(GG=1, JT=1, AA=1, TI=2, EV=1, AC=1),
           3: dict(GG=1, JT=1, AA=1, NOC=1, TI=2, EV=1, AC=1)}
ESC = {
    'Base': dict(desc='Plan actual del informe', arpu=19.89, cli=[250, 600, 960, 1150, 1300] + [1300] * 5,
                 dot=DOT_ORG, wan_p=0.40, wan_min=[5000, 7500, 10000], wan_mbps=10, otros=2150, recon=1.0, ampl4=16000, ampl6=0),
    'Ajustado': dict(desc='Plan ajustado propuesto', arpu=21.00, cli=[250, 600, 960, 1200, 1400, 1500] + [1600] * 4,
                     dot=DOT_ADJ, wan_p=0.30, wan_min=[0, 0, 0], wan_mbps=10, otros=1800, recon=0.5, ampl4=19000, ampl6=11000),
}
COM = dict(tasa=0.12, churn=0.015, alta=129.96, fase1=99302, fase2=93137, conting=0.05, preop=3000, mant=0.02, var=0.06,
           poste=8.83, postes1=559, postes2=1126, carga=1.35, part=0.15, ir=0.25, vida=10)


def nomina(dot, i):
    return sum(SAL[k][1] * v for k, v in dot[min(i, 3)].items())


def modelo(e, **over):
    e = {**e, **over}; c = COM
    cli = [0] + e['cli']; avg = [0] + [(cli[i - 1] + cli[i]) / 2 for i in range(1, N + 1)]
    rev = [avg[i] * e['arpu'] * 12 for i in range(N + 1)]
    wan = [0] + [max(e['wan_min'][i - 1] if i <= 3 else 0, e['wan_mbps'] * cli[i]) for i in range(1, N + 1)]
    postes = [0, c['postes1']] + [c['postes2']] * (N - 1)
    sal = [0] + [nomina(e['dot'], i) * 12 * c['carga'] * e.get('k_staff', 1) for i in range(1, N + 1)]
    opex = [0] + [sal[i] + wan[i] * e['wan_p'] * 12 + postes[i] * c['poste'] + e['otros'] * 12 + c['var'] * rev[i]
                  + c['mant'] * (c['fase1'] + c['fase2']) * e.get('k_capex', 1) for i in range(1, N + 1)]
    altas_n = [0] + [max(0, cli[i] - cli[i - 1]) for i in range(1, N + 1)]
    altas_r = [0] + [c['churn'] * 12 * avg[i] for i in range(1, N + 1)]
    capex = [0] * (N + 1)
    capex[0] = c['fase1'] * (1 + c['conting']) * e.get('k_capex', 1) + c['preop'] + nomina(e['dot'], 1) * 3 * c['carga']
    capex[1] += c['fase2'] * (1 + c['conting']) * e.get('k_capex', 1); capex[4] += e['ampl4']; capex[6] += e['ampl6']
    for i in range(N + 1): capex[i] += (altas_n[i] + altas_r[i] * e['recon']) * c['alta']
    dep = [sum(capex[:i]) / c['vida'] for i in range(N + 1)]
    fc, tax, loss, filas = [], [], 0, []
    for i in range(N + 1):
        ebitda = rev[i] - opex[i]; ebt = ebitda - dep[i]
        base_imp = max(0, ebt - loss); loss = max(0, loss - ebt)
        t = base_imp * (c['part'] + (1 - c['part']) * c['ir'])
        f = ebitda - t - capex[i]
        res = sum(capex[j] * j for j in range(N + 1)) / c['vida'] if i == N else 0
        fc.append(f + res); tax.append(t)
        filas.append(dict(a=i, cli=cli[i], rev=rev[i], opex=opex[i], ebitda=ebitda, dep=dep[i], tax=t, capex=capex[i], res=res, fc=f + res))
    van = sum(fc[i] / (1 + c['tasa']) ** i for i in range(N + 1))
    g = lambda x: sum(fc[i] / (1 + x) ** i for i in range(N + 1))
    tir = None
    if g(-0.6) * g(1.5) < 0:
        lo, hi = -0.6, 1.5
        for _ in range(100):
            m = (lo + hi) / 2
            if g(lo) * g(m) <= 0: hi = m
            else: lo = m
        tir = m
    acc, pb, acum = 0, None, []
    for i in range(N + 1):
        acc += fc[i] / (1 + c['tasa']) ** i; acum.append(acc)
        if acc >= 0 and pb is None and i > 0:
            prev = acum[i - 1]; pb = i - 1 + (-prev) / (acc - prev)
    return dict(van=van, tir=tir, pb=pb, filas=filas, acum=acum, ebitda_mad=filas[-1]['ebitda'] / filas[-1]['rev'])


def biseccion(f, lo, hi):
    for _ in range(80):
        m = (lo + hi) / 2
        if f(lo) * f(m) <= 0: hi = m
        else: lo = m
    return m


R = {k: modelo(v) for k, v in ESC.items()}
for k in R: print(k, round(R[k]['van']), R[k]['tir'], R[k]['pb'], round(R[k]['ebitda_mad'], 3))
eq = {k: biseccion(lambda a: modelo(ESC[k], arpu=a)['van'], 10, 60) for k in ESC}
print('ARPU equilibrio', eq)

# ---------------- sensibilidad (escenario ajustado y base) ----------------
sens_def = [('ARPU', 'arpu', lambda e, s: dict(arpu=e['arpu'] * s)),
            ('Clientes', 'cli', lambda e, s: dict(cli=[round(x * s) for x in e['cli']])),
            ('Nómina', 'k_staff', lambda e, s: dict(k_staff=s)),
            ('Precio del tránsito IP', 'wan_p', lambda e, s: dict(wan_p=e['wan_p'] * s)),
            ('Inversión en red', 'k_capex', lambda e, s: dict(k_capex=s))]
sens = {}
for k in ESC:
    sens[k] = [(n, modelo(ESC[k], **fn(ESC[k], 0.8))['van'], modelo(ESC[k], **fn(ESC[k], 1.2))['van']) for n, _, fn in sens_def]


# ---------------- Excel con fórmulas ----------------
def hoja(wb, nombre, e):
    ws = wb.create_sheet(nombre); c = COM
    B = Font(bold=True); H = PatternFill('solid', fgColor='DDEBF7'); Y = PatternFill('solid', fgColor='FFF2CC')
    ws['A1'] = 'Flujo de caja – escenario %s (%s). USD sin IVA. Celdas amarillas: supuestos editables.' % (nombre.split('_')[1], e['desc']); ws['A1'].font = Font(bold=True, size=12)
    sup = [('Tasa de descuento', c['tasa']), ('ARPU mensual sin IVA (USD)', e['arpu']), ('Abandono mensual (churn)', c['churn']),
           ('Costo de alta: acometida + ONT (USD, R18)', c['alta']), ('Fracción del costo de alta en reposiciones', e['recon']),
           ('Inversión fase 1 (USD, presupuesto)', c['fase1']), ('Inversión fase 2 (USD, presupuesto)', c['fase2']),
           ('Gastos preoperativos: constitución y trámites (USD)', c['preop']), ('Ampliación año 4: 3.ª OLT y segundos splitters (USD)', e['ampl4']), ('Ampliación año 6: 4.ª OLT y segundos splitters (USD)', e['ampl6']),
           ('Precio del tránsito IP (USD por Mbps al mes)', e['wan_p']), ('Tránsito contratado por cliente (Mbps)', e['wan_mbps']),
           ('Arriendo de poste (USD por poste al año)', c['poste']), ('Otros gastos fijos (USD al mes)', e['otros']),
           ('Gastos variables (% de ingresos)', c['var']), ('Mantenimiento de planta externa (% de la inversión)', c['mant']),
           ('Factor de carga social sobre sueldos', c['carga']), ('Participación de trabajadores', c['part']),
           ('Impuesto a la renta', c['ir']), ('Vida útil para depreciación (años)', c['vida']), ('Contingencia sobre la construcción', c['conting'])]
    P = {}
    for j, (t, v) in enumerate(sup):
        r = 3 + j; ws.cell(r, 1, t); ws.cell(r, 2, v).fill = Y; P[t.split(' (')[0]] = 'B%d' % r
        if isinstance(v, float) and v < 1: ws.cell(r, 2).number_format = '0.0%' if t.startswith(('Tasa', 'Abandono', 'Gastos var', 'Mant', 'Particip', 'Impuesto', 'Contingencia')) else '0.00'
    p = lambda k: '$' + P[k][0] + '$' + P[k][1:]
    # Nómina
    r0 = 25; ws.cell(r0, 1, 'Personal: sueldo mensual y dotación por año').font = B
    ws.cell(r0 + 1, 1, 'Cargo').font = B; ws.cell(r0 + 1, 2, 'Sueldo (USD/mes)').font = B
    col0 = 4
    for i in range(N + 1): ws.cell(r0 + 1, col0 + i, 'Año %d' % i).font = B
    for j, k in enumerate(SAL):
        r = r0 + 2 + j; ws.cell(r, 1, SAL[k][0]); ws.cell(r, 2, SAL[k][1]).fill = Y
        for i in range(1, N + 1): ws.cell(r, col0 + i, e['dot'][min(i, 3)].get(k, 0)).fill = Y
    rN = r0 + 2 + len(SAL); ws.cell(rN, 1, 'Personas').font = B; ws.cell(rN + 1, 1, 'Nómina mensual (USD)').font = B
    for i in range(1, N + 1):
        cl = L(col0 + i)
        ws.cell(rN, col0 + i, '=SUM(%s%d:%s%d)' % (cl, r0 + 2, cl, rN - 1))
        ws.cell(rN + 1, col0 + i, '=SUMPRODUCT($B$%d:$B$%d,%s%d:%s%d)' % (r0 + 2, rN - 1, cl, r0 + 2, cl, rN - 1))
    nom = rN + 1
    # Flujo
    f0 = nom + 3; ws.cell(f0 - 1, 1, 'Flujo de caja').font = B
    rows = ['Año', 'Clientes a fin de año', 'Clientes promedio', 'Altas nuevas', 'Reposiciones por abandono', 'Tránsito IP contratado (Mbps)',
            'Postes arrendados', 'Ingresos por servicio', 'Sueldos y cargas', 'Tránsito IP', 'Arriendo de postes', 'Otros gastos fijos',
            'Gastos variables', 'Mantenimiento de planta externa', 'Total gastos de operación', 'EBITDA', 'Depreciación',
            'Utilidad antes de impuestos', 'Pérdida acumulada por amortizar', 'Base imponible', 'Participación e impuesto a la renta',
            'Inversión en red y altas', 'Valor residual', 'Flujo de caja neto', 'Flujo descontado', 'Flujo descontado acumulado']
    R_ = {n: f0 + j for j, n in enumerate(rows)}
    for n, r in R_.items(): ws.cell(r, 1, n).font = B if n in ('EBITDA', 'Flujo de caja neto', 'Ingresos por servicio', 'Total gastos de operación') else Font()
    for i in range(N + 1):
        C = L(col0 + i); Pv = L(col0 + i - 1) if i else None; cc = col0 + i
        s = lambda n, v: ws.cell(R_[n], cc, v)
        s('Año', i); ws.cell(R_['Año'], cc).font = B
        if i == 0:
            for n in rows[1:]:
                s(n, 0)
            s('Inversión en red y altas', '=%s*(1+%s)+%s+3*%s*%s%d' % (p('Inversión fase 1'), p('Contingencia sobre la construcción'), p('Gastos preoperativos: constitución y trámites'), p('Factor de carga social sobre sueldos'), L(col0 + 1), nom))
            s('Flujo de caja neto', '=%s%d-%s%d-%s%d+%s%d' % (C, R_['EBITDA'], C, R_['Participación e impuesto a la renta'], C, R_['Inversión en red y altas'], C, R_['Valor residual']))
            s('Flujo descontado', '=%s%d/(1+%s)^%s%d' % (C, R_['Flujo de caja neto'], p('Tasa de descuento'), C, R_['Año']))
            s('Flujo descontado acumulado', '=%s%d' % (C, R_['Flujo descontado']))
            continue
        s('Clientes a fin de año', e['cli'][i - 1]); ws.cell(R_['Clientes a fin de año'], cc).fill = Y
        s('Clientes promedio', '=(%s%d+%s%d)/2' % (Pv, R_['Clientes a fin de año'], C, R_['Clientes a fin de año']))
        s('Altas nuevas', '=MAX(0,%s%d-%s%d)' % (C, R_['Clientes a fin de año'], Pv, R_['Clientes a fin de año']))
        s('Reposiciones por abandono', '=%s*12*%s%d' % (p('Abandono mensual'), C, R_['Clientes promedio']))
        s('Tránsito IP contratado (Mbps)', '=MAX(%d,%s*%s%d)' % (e['wan_min'][i - 1] if i <= 3 else 0, p('Tránsito contratado por cliente'), C, R_['Clientes a fin de año']))
        s('Postes arrendados', COM['postes1'] if i == 1 else COM['postes2'])
        s('Ingresos por servicio', '=%s%d*%s*12' % (C, R_['Clientes promedio'], p('ARPU mensual sin IVA')))
        s('Sueldos y cargas', '=%s%d*12*%s' % (C, nom, p('Factor de carga social sobre sueldos')))
        s('Tránsito IP', '=%s%d*%s*12' % (C, R_['Tránsito IP contratado (Mbps)'], p('Precio del tránsito IP')))
        s('Arriendo de postes', '=%s%d*%s' % (C, R_['Postes arrendados'], p('Arriendo de poste')))
        s('Otros gastos fijos', '=%s*12' % p('Otros gastos fijos'))
        s('Gastos variables', '=%s*%s%d' % (p('Gastos variables'), C, R_['Ingresos por servicio']))
        s('Mantenimiento de planta externa', '=%s*(%s+%s)' % (p('Mantenimiento de planta externa'), p('Inversión fase 1'), p('Inversión fase 2')))
        s('Total gastos de operación', '=SUM(%s%d:%s%d)' % (C, R_['Sueldos y cargas'], C, R_['Mantenimiento de planta externa']))
        s('EBITDA', '=%s%d-%s%d' % (C, R_['Ingresos por servicio'], C, R_['Total gastos de operación']))
        s('Depreciación', '=SUM($%s%d:%s%d)/%s' % (L(col0), R_['Inversión en red y altas'], Pv, R_['Inversión en red y altas'], p('Vida útil para depreciación')))
        s('Utilidad antes de impuestos', '=%s%d-%s%d' % (C, R_['EBITDA'], C, R_['Depreciación']))
        s('Base imponible', '=MAX(0,%s%d-%s%d)' % (C, R_['Utilidad antes de impuestos'], Pv, R_['Pérdida acumulada por amortizar']))
        s('Pérdida acumulada por amortizar', '=MAX(0,%s%d-%s%d)' % (Pv, R_['Pérdida acumulada por amortizar'], C, R_['Utilidad antes de impuestos']))
        s('Participación e impuesto a la renta', '=%s%d*(%s+(1-%s)*%s)' % (C, R_['Base imponible'], p('Participación de trabajadores'), p('Participación de trabajadores'), p('Impuesto a la renta')))
        inv = '=(%s%d+%s%d*%s)*%s' % (C, R_['Altas nuevas'], C, R_['Reposiciones por abandono'], p('Fracción del costo de alta en reposiciones'), p('Costo de alta: acometida + ONT'))
        if i == 1: inv += '+%s*(1+%s)' % (p('Inversión fase 2'), p('Contingencia sobre la construcción'))
        if i == 4: inv += '+' + p('Ampliación año 4: 3.ª OLT y segundos splitters')
        if i == 6: inv += '+' + p('Ampliación año 6: 4.ª OLT y segundos splitters')
        s('Inversión en red y altas', inv)
        s('Valor residual', '=SUMPRODUCT($%s%d:$%s%d,$%s%d:$%s%d)/%s' % (L(col0), R_['Inversión en red y altas'], L(col0 + N), R_['Inversión en red y altas'], L(col0), R_['Año'], L(col0 + N), R_['Año'], p('Vida útil para depreciación')) if i == N else 0)
        s('Flujo de caja neto', '=%s%d-%s%d-%s%d+%s%d' % (C, R_['EBITDA'], C, R_['Participación e impuesto a la renta'], C, R_['Inversión en red y altas'], C, R_['Valor residual']))
        s('Flujo descontado', '=%s%d/(1+%s)^%s%d' % (C, R_['Flujo de caja neto'], p('Tasa de descuento'), C, R_['Año']))
        s('Flujo descontado acumulado', '=%s%d+%s%d' % (Pv, R_['Flujo descontado acumulado'], C, R_['Flujo descontado']))
    for r in range(R_['Clientes a fin de año'], R_['Flujo descontado acumulado'] + 1):
        for i in range(N + 1): ws.cell(r, col0 + i).number_format = '#,##0;[Red]-#,##0'
    rk = R_['Flujo descontado acumulado'] + 2
    fcr = '%s%d:%s%d' % (L(col0), R_['Flujo de caja neto'], L(col0 + N), R_['Flujo de caja neto'])
    ws.cell(rk, 1, 'VAN (USD)').font = B; ws.cell(rk, 2, '=%s%d+NPV(%s,%s%d:%s%d)' % (L(col0), R_['Flujo de caja neto'], p('Tasa de descuento'), L(col0 + 1), R_['Flujo de caja neto'], L(col0 + N), R_['Flujo de caja neto'])).number_format = '#,##0;[Red]-#,##0'
    ws.cell(rk + 1, 1, 'TIR').font = B; ws.cell(rk + 1, 2, '=IFERROR(IRR(%s),IFERROR(IRR(%s,-0.05),"no existe"))' % (fcr, fcr)).number_format = '0.0%'
    ws.cell(rk + 2, 1, 'Margen EBITDA en el año 10').font = B; ws.cell(rk + 2, 2, '=%s%d/%s%d' % (L(col0 + N), R_['EBITDA'], L(col0 + N), R_['Ingresos por servicio'])).number_format = '0.0%'
    ws.column_dimensions['A'].width = 52; ws.column_dimensions['B'].width = 14; ws.column_dimensions['C'].width = 3
    for i in range(N + 1): ws.column_dimensions[L(col0 + i)].width = 11
    ws.freeze_panes = 'D3'
    return rk


wb = openpyxl.Workbook(); wb.remove(wb.active)
ws = wb.create_sheet('Resumen')
ws['A1'] = 'Evaluación financiera – ISP FTTH Cuenca (10 años de operación)'; ws['A1'].font = Font(bold=True, size=13)
ws['A2'] = 'Generado por Scripts/rentabilidad.py. Los flujos usan las fórmulas de cada hoja; los supuestos amarillos se pueden editar.'
hdr = ['Escenario', 'Descripción', 'VAN (USD)', 'TIR', 'Margen EBITDA año 10']
for j, h in enumerate(hdr): ws.cell(4, 1 + j, h).font = Font(bold=True)
for j, k in enumerate(ESC):
    rk = hoja(wb, 'Flujo_' + k, ESC[k])
    ws.cell(5 + j, 1, k); ws.cell(5 + j, 2, ESC[k]['desc'])
    ws.cell(5 + j, 3, "='Flujo_%s'!B%d" % (k, rk)).number_format = '#,##0;[Red]-#,##0'
    ws.cell(5 + j, 4, "='Flujo_%s'!B%d" % (k, rk + 1)).number_format = '0.0%'
    ws.cell(5 + j, 5, "='Flujo_%s'!B%d" % (k, rk + 2)).number_format = '0.0%'
ws['A8'] = 'Sensibilidad del VAN (USD) a variaciones de ±20 % (calculada en Python con el mismo modelo)'; ws['A8'].font = Font(bold=True)
r = 9
for k in ESC:
    ws.cell(r, 1, 'Escenario ' + k).font = Font(bold=True); ws.cell(r, 2, '-20 %'); ws.cell(r, 3, '+20 %'); r += 1
    for n, a, b in sens[k]:
        ws.cell(r, 1, n); ws.cell(r, 2, round(a)); ws.cell(r, 3, round(b)); r += 1
    ws.cell(r, 1, 'ARPU de equilibrio (VAN = 0)'); ws.cell(r, 2, round(eq[k], 2)); r += 2
ws.column_dimensions['A'].width = 34; ws.column_dimensions['B'].width = 26; ws.column_dimensions['C'].width = 14

# ampliación sobre los 960 clientes de la red construida: un segundo splitter 1:4 por caja (cajas de 8 puertos), sin cable nuevo.
# Precios unitarios del libro de APU; los splitters usan solo la mano de obra y el equipo de R05 y R07, con 25 % de indirectos y 10 % de utilidad.
wa = wb.create_sheet('Ampliacion')
wa['A1'] = 'Costo de ampliar la red sobre 960 clientes (USD sin IVA)'; wa['A1'].font = Font(bold=True, size=12)
wa['A2'] = 'La red construida tiene 240 cajas × 4 puertos = 960 clientes. Cada caja admite un segundo splitter 1:4 y cada sector un segundo puerto PON, con los hilos ya tendidos.'
for j, h in enumerate(['Concepto', 'PU', 'Plan actual, año 4 (a 1,300)', 'Plan ajustado, año 4 (a 1,400)', 'Plan ajustado, año 6 (a 1,600)', 'Origen del PU']): wa.cell(4, 1 + j, h).font = Font(bold=True)
for j, v in enumerate([340, 440, 200]): wa.cell(5, 3 + j, v).fill = PatternFill('solid', fgColor='FFF2CC')
wa.cell(5, 1, 'Clientes adicionales')
filas_a = [('Splitters 1:4 adicionales en cajas NAP', '=ROUND((8+37.10)*1.25*1.1,2)', '=ROUNDUP({c}5/4,0)', 'M11 (8 USD) + MO y EQ de R07'),
           ('Puertos PON: módulos XGS-PON', 331.43, '=ROUNDUP({c}5/32,0)', 'R14'),
           ('Splitters 1:8 adicionales en mufas', '=ROUND((12+66.51)*1.25*1.1,2)', '={c}7', 'M09 (12 USD) + MO y EQ de R05'),
           ('OLT de 16 puertos', 3439.73, '=1', 'R13'),
           ('Fusiones (11 por puerto PON y 1 por splitter 1:4)', 3.77, '=11*{c}7+{c}6', 'R08'),
           ('Certificación (2 hilos por puerto PON y 1 por splitter 1:4)', 6.75, '=2*{c}7+{c}6', 'R09')]
for i, (n_, pu, f, o) in enumerate(filas_a, 6):
    wa.cell(i, 1, n_); wa.cell(i, 2, pu).number_format = '#,##0.00'; wa.cell(i, 6, o)
    for c_ in 'CDE': wa[c_ + str(i)] = f.format(c=c_)
wa.cell(12, 1, 'Total calculado').font = Font(bold=True); wa.cell(13, 1, 'Monto usado en el flujo de caja').font = Font(bold=True)
for c_, v in zip('CDE', (ESC['Base']['ampl4'], ESC['Ajustado']['ampl4'], ESC['Ajustado']['ampl6'])):
    wa[c_ + '12'] = '=SUMPRODUCT($B$6:$B$11,%s6:%s11)' % (c_, c_); wa[c_ + '12'].number_format = '#,##0'
    wa[c_ + '13'] = v; wa[c_ + '13'].number_format = '#,##0'
for c_, w_ in zip('ABCDEF', (56, 10, 28, 30, 30, 32)): wa.column_dimensions[c_].width = w_
wb.save(XL)

# verificación: recalcular con LibreOffice y comparar el VAN
tmp = tempfile.mkdtemp()
subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', tmp, XL], check=True, capture_output=True)
wv = openpyxl.load_workbook(os.path.join(tmp, os.path.basename(XL)), data_only=True)['Resumen']
for j, k in enumerate(ESC):
    v = wv.cell(5 + j, 3).value
    print('Excel', k, v, wv.cell(5 + j, 4).value, 'dif', round(v - R[k]['van'], 2))
    assert abs(v - R[k]['van']) < 1, 'el Excel no coincide con el modelo'


# ---------------- LaTeX ----------------
def n0(x): return f'{x:,.0f}'.replace('-', '$-$') if x < 0 else f'{x:,.0f}'


for k in ESC:
    t = []
    for f in R[k]['filas']:
        t.append('%d & %s & %s & %s & %s & %s & %s & %s & %s \\\\' % (f['a'], n0(f['cli']), n0(f['rev']), n0(f['opex']), n0(f['ebitda']), n0(f['tax']), n0(f['capex'] - f['res']), n0(f['fc']), n0(R[k]['acum'][f['a']])))
    open(DAT + 'rent_flujo_%s.tex' % k.lower(), 'w').write('\n'.join(t) + '\n')
t = []
for k in ESC:
    x = R[k]
    t.append('%s & %s & %s & %s & %.0f\\%% & %.2f \\\\' % ({'Base': 'Plan actual', 'Ajustado': 'Plan ajustado'}[k], n0(x['van']), ('%.1f\\%%' % (100 * x['tir'])).replace('-', '$-$') if x['tir'] is not None else 'no existe',
                                                       ('%.1f años' % x['pb']) if x['pb'] else 'más de 10 años', 100 * x['ebitda_mad'], eq[k]))
open(DAT + 'rent_escenarios.tex', 'w').write('\n'.join(t) + '\n')
t = []
for (n, a, b), (_, a2, b2) in zip(sens['Base'], sens['Ajustado']):
    t.append('%s & %s & %s & %s & %s \\\\' % (n, n0(a), n0(b), n0(a2), n0(b2)))
open(DAT + 'rent_sensibilidad.tex', 'w').write('\n'.join(t) + '\n')
t = []
for k in SAL:
    t.append('%s & %s & %s & %s & %s & %s \\\\' % (SAL[k][0], n0(SAL[k][1]), DOT_ORG[1].get(k, 0), DOT_ORG[3].get(k, 0), DOT_ADJ[1].get(k, 0), DOT_ADJ[3].get(k, 0)))
t.append('\\midrule\n\\textbf{Total de personas} & & %d & %d & %d & %d \\\\' % (sum(DOT_ORG[1].values()), sum(DOT_ORG[3].values()), sum(DOT_ADJ[1].values()), sum(DOT_ADJ[3].values())))
t.append('\\textbf{Nómina mensual con cargas (USD)} & & %s & %s & %s & %s \\\\' % tuple(n0(nomina(d, i) * COM['carga']) for d, i in [(DOT_ORG, 1), (DOT_ORG, 3), (DOT_ADJ, 1), (DOT_ADJ, 3)]))
open(DAT + 'rent_personal.tex', 'w').write('\n'.join(t) + '\n')

# ---------------- figura ----------------
fig, ax = plt.subplots(figsize=(8.5, 4.2), dpi=200)
cols = {'Base': '#C0504D', 'Ajustado': '#1F77B4'}
for k in ESC:
    ax.plot(range(N + 1), [v / 1000 for v in R[k]['acum']], marker='o', lw=2, color=cols[k], label='%s (VAN %s USD)' % ({'Base': 'Plan actual', 'Ajustado': 'Plan ajustado'}[k], n0(R[k]['van']).replace('$-$', '−')))
ax.axhline(0, color='0.3', lw=0.8)
ax.set_xlabel('Año de operación'); ax.set_ylabel('Flujo descontado acumulado (miles de USD)')
ax.set_xticks(range(N + 1)); ax.grid(alpha=0.3); ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.16), ncol=2, frameon=False)
ax.spines[['top', 'right']].set_visible(False)
fig.tight_layout(); fig.savefig(IMG); print('ok')
