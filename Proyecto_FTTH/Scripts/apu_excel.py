# Genera el libro de APU y presupuesto del proyecto FTTH (fórmulas vivas).
# Uso: uv run --no-project --with openpyxl python -I apu_excel.py
# Salida: Proyecto_FTTH/Presupuesto/APU_Presupuesto_FTTH.xlsx
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L

OUT = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Presupuesto/'
os.makedirs(OUT, exist_ok=True)
wb = Workbook()
AZ = PatternFill('solid', fgColor='1F3B5C'); GR = PatternFill('solid', fgColor='E8EEF4'); AM = PatternFill('solid', fgColor='FFF2CC')
B = Font(bold=True); BW = Font(bold=True, color='FFFFFF'); T = Font(bold=True, size=13)
th = Side(style='thin', color='999999'); BOX = Border(top=th, bottom=th, left=th, right=th)
USD = '#,##0.00'; USD4 = '#,##0.0000'; PCT = '0.0%'

def head(ws, r, vals, widths=None):
    for i, v in enumerate(vals, 1):
        c = ws.cell(r, i, v); c.font = BW; c.fill = AZ; c.alignment = Alignment(wrap_text=True, vertical='center'); c.border = BOX
    if widths:
        for i, w in enumerate(widths, 1): ws.column_dimensions[L(i)].width = w

# ---------------- Parámetros ----------------
wp = wb.active; wp.title = 'Parametros'
wp['A1'] = 'PARÁMETROS GENERALES DEL PRESUPUESTO'; wp['A1'].font = T
par = [('Indirectos (obra por contratista)', 0.25, 'Curso: rango óptimo 25 % del CD (Precios unitarios 2026, diap. 31)'),
       ('Utilidad (obra por contratista)', 0.10, 'Curso: 10-15 % de (CD+CI) (diap. 32)'),
       ('Indirectos (suministro directo del ISP)', 0.10, 'Supuesto: importación, fletes y administración de compra'),
       ('Utilidad (suministro directo del ISP)', 0.00, 'El ISP no se paga utilidad a sí mismo'),
       ('IVA', 0.15, 'SRI: 15 % desde abril de 2024; se suma al total, no al PU'),
       ('Herramienta menor (% de mano de obra)', 0.05, 'Curso: 3-5 %, habitual 5 % (diap. 27)'),
       ('Factor de cable (flecha, bajantes, reservas)', 1.10, 'Diseño: 10 % sobre la longitud de ruta')]
head(wp, 3, ['Parámetro', 'Valor', 'Fuente / criterio'], [44, 12, 70])
P = {}
for i, (n, v, f) in enumerate(par, 4):
    wp.cell(i, 1, n); c = wp.cell(i, 2, v); c.fill = AM; c.number_format = PCT if v < 1 else '0.00'; wp.cell(i, 3, f)
    P[n] = "Parametros!$B$%d" % i
CI_C, U_C = P['Indirectos (obra por contratista)'], P['Utilidad (obra por contratista)']
CI_S, U_S = P['Indirectos (suministro directo del ISP)'], P['Utilidad (suministro directo del ISP)']
IVA, HM, FC = P['IVA'], P['Herramienta menor (% de mano de obra)'], P['Factor de cable (flecha, bajantes, reservas)']
wp['A13'] = 'Celdas amarillas: valores editables. Todo el libro se recalcula a partir de ellas y de la hoja Insumos.'
wp['A13'].font = Font(italic=True)

# ---------------- Mano de obra ----------------
wm = wb.create_sheet('Mano_de_obra')
wm['A1'] = 'MANO DE OBRA: COSTO HORARIO REAL'; wm['A1'].font = T
head(wm, 3, ['Concepto', 'Base de cálculo', 'USD / año'], [46, 30, 14])
rows = [('Remuneración (SBU 2026 = USD 482)', '12 × SBU', '=12*482'), ('Décimo tercer sueldo', '1/12 de lo percibido', '=482'),
        ('Décimo cuarto sueldo', '1 SBU', '=482'), ('Aporte patronal IESS + IECE + SECAP', '12,15 % de la remuneración', '=0.1215*C4'),
        ('Fondos de reserva', '8,33 % (desde el 2.º año)', '=0.0833*C4'), ('Costo anual total', '', '=SUM(C4:C8)'),
        ('Horas efectivas por año', '235 días × 8 h', 1880), ('Factor de salario real', 'costo anual / remuneración', '=C9/C4'),
        ('Costo real por hora (SBU)', 'costo anual / horas', '=C9/C10')]
for i, (a, b, c) in enumerate(rows, 4):
    wm.cell(i, 1, a); wm.cell(i, 2, b); x = wm.cell(i, 3, c); x.number_format = USD
wm['A9'].font = B; wm['A12'].font = B
wm['A14'] = 'Jornal real por categoría (USD/h)'; wm['A14'].font = B
head(wm, 15, ['Categoría', 'Fuente', 'USD / h'])
MO = {}
cats = [('Técnico supervisor de redes', 4.95, 'Curso, APU de ejemplo (diap. 35); actualizar con tabla de Contraloría'),
        ('Liniero / técnico instalador', 4.45, 'Curso, APU de ejemplo (diap. 35)'),
        ('Ayudante', 4.22, 'Curso: costo real con SBU 2026 (diap. 24)'),
        ('Técnico empalmador / certificador', 4.95, 'Supuesto: misma categoría que el supervisor'),
        ('Técnico integrador de equipos', 4.95, 'Supuesto: misma categoría que el supervisor')]
for i, (n, v, f) in enumerate(cats, 16):
    wm.cell(i, 1, n); wm.cell(i, 2, f); c = wm.cell(i, 3, v); c.fill = AM; c.number_format = USD
    MO[n] = "Mano_de_obra!$C$%d" % i

# ---------------- Insumos (banco de precios) ----------------
wi = wb.create_sheet('Insumos')
wi['A1'] = 'BANCO DE PRECIOS DE MATERIALES, EQUIPOS Y HERRAMIENTAS (USD sin IVA)'; wi['A1'].font = T
head(wi, 3, ['Código', 'Descripción', 'Unidad', 'Precio USD', 'Estado', 'Fuente'], [8, 52, 8, 12, 14, 70])
CUR = 'Curso: APU de ejemplo, Precios unitarios 2026'
ins = [
    ('M01', 'Cable ADSS 12 hilos G.652D, vano 100 m', 'm', 0.55, 'Por cotizar', 'Estimado proporcional al de 48 hilos del curso'),
    ('M02', 'Cable ADSS 24 hilos G.652D, vano 100 m', 'm', 0.80, 'Por cotizar', 'Estimado proporcional al de 48 hilos del curso'),
    ('M03', 'Cable ADSS 48 hilos G.652D, vano 100 m', 'm', 1.20, 'Referencia', CUR),
    ('M04', 'Cable ADSS 96 hilos G.652D, vano 100 m', 'm', 2.10, 'Por cotizar', 'Estimado proporcional al de 48 hilos del curso'),
    ('M05', 'Herraje de suspensión', 'u', 14.50, 'Referencia', CUR),
    ('M06', 'Herraje de retención', 'u', 18.00, 'Referencia', CUR),
    ('M07', 'Soporte de reserva (raqueta)', 'u', 35.00, 'Referencia', CUR),
    ('M08', 'Manga de empalme 48 fusiones con bandejas', 'u', 60.00, 'Por cotizar', 'Estimado'),
    ('M09', 'Splitter PLC 1:8 para mufa (sin conectores)', 'u', 12.00, 'Por cotizar', 'Estimado'),
    ('M10', 'Caja NAP 8 puertos SC/APC, IP65', 'u', 25.00, 'Por cotizar', 'Estimado'),
    ('M11', 'Splitter PLC 1:4 SC/APC para caja NAP', 'u', 8.00, 'Por cotizar', 'Estimado'),
    ('M12', 'Protector de fusión 60 mm', 'u', 0.10, 'Por cotizar', 'Estimado'),
    ('M13', 'Fleje, hebilla y soporte para caja o mufa', 'u', 5.00, 'Por cotizar', 'Estimado'),
    ('M14', 'Etiqueta de identificación con brida (ARCOTEL)', 'u', 0.80, 'Por cotizar', 'Estimado'),
    ('M15', 'Poste de hormigón 12 m, 500 kg', 'u', 300.00, 'Por cotizar', 'CNEL EP, presupuestos referenciales (206-323 USD, 2016), actualizado'),
    ('M16', 'Material de base y relleno para poste', 'glb', 15.00, 'Por cotizar', 'Estimado'),
    ('M17', 'Tubería metálica galvanizada 2"', 'm', 12.00, 'Por cotizar', 'Estimado'),
    ('M18', 'Abrazadera para tubería en estructura de puente', 'u', 3.00, 'Por cotizar', 'Estimado'),
    ('M19', 'OLT XGS-PON 16 puertos, fuentes redundantes', 'u', 3000.00, 'Por cotizar', 'Rango 2,500-3,000 USD (Alibaba, OLT combo 16 p.); Ubiquiti OLT XGS 8 p.: 2,499 USD (store.ui.com)'),
    ('M20', 'Módulo óptico XGS-PON N1', 'u', 300.00, 'Por cotizar', 'Valor referencial del informe (Tabla de fases)'),
    ('M21', 'Router de borde BGP/CGNAT, 10G', 'u', 1000.00, 'Por cotizar', 'Estimado (equipo tipo MikroTik CCR2116)'),
    ('M22', 'Servidor de gestión (RADIUS, OSS/BSS, monitoreo)', 'u', 2500.00, 'Por cotizar', 'Estimado'),
    ('M23', 'Rack 42U con organizadores', 'u', 450.00, 'Por cotizar', 'Estimado'),
    ('M24', 'ODF 96 puertos con pigtails SC/APC', 'u', 350.00, 'Por cotizar', 'Estimado'),
    ('M25', 'UPS en línea 3 kVA con baterías', 'u', 900.00, 'Por cotizar', 'Estimado'),
    ('M26', 'Sistema de puesta a tierra del nodo', 'glb', 300.00, 'Por cotizar', 'Estimado'),
    ('M27', 'Patch cords y accesorios de cabecera', 'glb', 50.00, 'Por cotizar', 'Estimado'),
    ('M28', 'Cable drop 1 hilo tipo figura 8', 'm', 0.18, 'Por cotizar', 'Estimado'),
    ('M29', 'Gancho / tensor para acometida', 'u', 1.00, 'Por cotizar', 'Estimado'),
    ('M30', 'Conector rápido SC/APC', 'u', 1.50, 'Por cotizar', 'Estimado'),
    ('M31', 'Roseta óptica', 'u', 3.00, 'Por cotizar', 'Estimado'),
    ('M32', 'ONT XGS-PON Wi-Fi 6', 'u', 50.00, 'Por cotizar', 'Rango mayorista 43-60 USD (Alibaba/Accio, dic. 2026)'),
    ('E01', 'Camión canasta con operador', 'h', 28.00, 'Referencia', CUR),
    ('E02', 'Kit de tendido (poleas, dinamómetro, tensor)', 'h', 4.00, 'Referencia', CUR),
    ('E03', 'Fusionadora de fibra (alquiler)', 'h', 8.00, 'Por cotizar', 'Estimado'),
    ('E04', 'OTDR y medidor de potencia (alquiler)', 'h', 10.00, 'Por cotizar', 'Estimado'),
    ('E05', 'Camión grúa con operador', 'h', 40.00, 'Por cotizar', 'Estimado'),
    ('E06', 'Camioneta de servicio', 'h', 10.00, 'Por cotizar', 'Estimado'),
]
I = {}
for i, (cod, d, u, p, e, f) in enumerate(ins, 4):
    for j, v in enumerate([cod, d, u, p, e, f], 1):
        c = wi.cell(i, j, v)
    wi.cell(i, 4).fill = AM; wi.cell(i, 4).number_format = USD
    if e == 'Por cotizar': wi.cell(i, 5).font = Font(color='B00000')
    I[cod] = ("Insumos!$D$%d" % i, d, u)
wi.freeze_panes = 'A4'

# ---------------- APU por rubro ----------------
# Cada rubro: código, descripción, unidad, tipo (C contratista / S suministro ISP), materiales [(insumo, cant)],
# mano de obra [(categoría, número, h/u)], equipos [(insumo, número, h/u)]. 'cable' = insumo del cable (fórmula polinómica)
JPM = 1308 / 39847  # juegos de herraje por metro de ruta (red trazada)
R_T = 8 / 500       # tendido urbano: 500 m por jornada (vanos de ~33 m)
def tendido(cod, nom, cab):
    return (cod, 'Tendido y tensado de cable ADSS %s (urbano, vanos de 33 m)' % nom, 'm', 'C',
            [(cab, '=%s' % FC), ('M05', round(JPM * 0.8, 4)), ('M06', round(JPM * 0.2, 4)), ('M07', 0.002)],
            [('Técnico supervisor de redes', 1, R_T), ('Liniero / técnico instalador', 2, R_T), ('Ayudante', 2, R_T)],
            [('E01', 1, R_T), ('E02', 1, R_T)], cab)
RUB = [
    tendido('R01', '12 hilos', 'M01'), tendido('R02', '24 hilos', 'M02'), tendido('R03', '48 hilos', 'M03'), tendido('R04', '96 hilos', 'M04'),
    ('R05', 'Instalación de mufa de sector con splitter PLC 1:8 (sin fusiones)', 'u', 'C',
     [('M08', 1), ('M09', 1), ('M13', 1), ('M07', 1)],
     [('Técnico empalmador / certificador', 1, 4), ('Ayudante', 1, 4)], [('E01', 1, 1)], None),
    ('R06', 'Instalación de manga de derivación troncal (sin fusiones)', 'u', 'C',
     [('M08', 1), ('M13', 1), ('M07', 1)],
     [('Técnico empalmador / certificador', 1, 3), ('Ayudante', 1, 3)], [('E01', 1, 1)], None),
    ('R07', 'Suministro e instalación de caja NAP con splitter 1:4', 'u', 'C',
     [('M10', 1), ('M11', 1), ('M13', 1)],
     [('Liniero / técnico instalador', 1, 1), ('Ayudante', 1, 1)], [('E01', 1, 1)], None),
    ('R08', 'Fusión de fibra óptica en mufa, manga, caja u ODF', 'u (hilo)', 'C',
     [('M12', 1)], [('Técnico empalmador / certificador', 1, 0.15), ('Ayudante', 1, 0.15)], [('E03', 1, 0.15)], None),
    ('R09', 'Certificación OTDR y de potencia por hilo', 'u (hilo)', 'C',
     [], [('Técnico empalmador / certificador', 1, 0.25), ('Ayudante', 1, 0.25)], [('E04', 1, 0.25)], None),
    ('R10', 'Etiquetado de cable en poste', 'u', 'C',
     [('M14', 1)], [('Liniero / técnico instalador', 1, 0.05), ('Ayudante', 1, 0.05)], [], None),
    ('R11', 'Plantado de poste de hormigón 12 m (vano mayor a 50 m)', 'u', 'C',
     [('M15', 1), ('M16', 1)],
     [('Técnico supervisor de redes', 1, 2), ('Liniero / técnico instalador', 2, 2), ('Ayudante', 2, 2)], [('E05', 1, 2)], None),
    ('R12', 'Cruce por puente en tubería metálica galvanizada', 'm', 'C',
     [('M17', 1.05), ('M18', 0.5)],
     [('Liniero / técnico instalador', 2, 0.267), ('Ayudante', 2, 0.267)], [('E01', 1, 0.267)], None),
    ('R13', 'Suministro e instalación de OLT XGS-PON 16 puertos', 'u', 'S',
     [('M19', 1), ('M27', 1)], [('Técnico integrador de equipos', 1, 8), ('Ayudante', 1, 8)], [], None),
    ('R14', 'Suministro e instalación de módulo óptico XGS-PON N1', 'u', 'S',
     [('M20', 1)], [('Técnico integrador de equipos', 1, 0.25)], [], None),
    ('R15', 'Suministro y configuración de router de borde', 'u', 'S',
     [('M21', 1)], [('Técnico integrador de equipos', 1, 8)], [], None),
    ('R16', 'Suministro y configuración de servidor de gestión', 'u', 'S',
     [('M22', 1)], [('Técnico integrador de equipos', 1, 16)], [], None),
    ('R17', 'Adecuación del Nodo PoP (rack, ODF, UPS, puesta a tierra)', 'glb', 'S',
     [('M23', 1), ('M24', 1), ('M25', 1), ('M26', 1)], [('Liniero / técnico instalador', 2, 24)], [('E06', 1, 4)], None),
    ('R18', 'Instalación de acometida (80 m) y ONT por cliente', 'u', 'S',
     [('M28', 80), ('M29', 4), ('M30', 2), ('M31', 1), ('M32', 1)],
     [('Liniero / técnico instalador', 1, 2.29), ('Ayudante', 1, 2.29)], [('E06', 1, 2.29)], None),
]
APU = {}
for cod, desc, uni, tipo, mats, mos, eqs, cab in RUB:
    ws = wb.create_sheet(cod)
    for col, w in zip('ABCDEF', [50, 10, 11, 13, 13, 13]): ws.column_dimensions[col].width = w
    ws['A1'] = 'ANÁLISIS DE PRECIO UNITARIO'; ws['A1'].font = T
    ws['A2'] = 'Rubro %s: %s' % (cod, desc); ws['A2'].font = B
    ws['A3'] = 'Unidad: %s' % uni
    ws['A4'] = 'Ejecución: ' + ('contratista de planta externa' if tipo == 'C' else 'suministro e instalación directa del ISP')
    r = 6
    head(ws, r, ['A. MATERIALES', 'Unidad', 'Cantidad', 'Precio USD', 'Total USD']); r += 1; a0 = r
    cab_row = None
    for k, q in mats:
        ref, d, u = I[k]
        ws.cell(r, 1, d); ws.cell(r, 2, u); ws.cell(r, 3, q).number_format = USD4; ws.cell(r, 4, '=' + ref).number_format = USD
        ws.cell(r, 5, '=C%d*D%d' % (r, r)).number_format = USD4
        if k == cab: cab_row = r
        r += 1
    ws.cell(r, 1, 'Subtotal materiales (M)').font = B; ws.cell(r, 5, '=SUM(E%d:E%d)' % (a0, r - 1) if mats else 0).number_format = USD4; rM = r; r += 2
    head(ws, r, ['B. MANO DE OBRA', 'Número', 'USD / h', 'Rend. h/u', 'Total USD']); r += 1; b0 = r
    for n, num, h in mos:
        ws.cell(r, 1, n); ws.cell(r, 2, num); ws.cell(r, 3, '=' + MO[n]).number_format = USD
        ws.cell(r, 4, h).number_format = USD4; ws.cell(r, 5, '=B%d*C%d*D%d' % (r, r, r)).number_format = USD4; r += 1
    ws.cell(r, 1, 'Subtotal mano de obra (MO)').font = B; ws.cell(r, 5, '=SUM(E%d:E%d)' % (b0, r - 1)).number_format = USD4; rMO = r; r += 2
    head(ws, r, ['C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE', 'Número', 'USD / h', 'Rend. h/u', 'Total USD']); r += 1; c0 = r
    ws.cell(r, 1, 'Herramienta menor (% de MO)'); ws.cell(r, 3, '=' + HM).number_format = PCT
    ws.cell(r, 5, '=C%d*E%d' % (r, rMO)).number_format = USD4; r += 1
    for k, num, h in eqs:
        ref, d, u = I[k]
        ws.cell(r, 1, d); ws.cell(r, 2, num); ws.cell(r, 3, '=' + ref).number_format = USD
        ws.cell(r, 4, h).number_format = USD4; ws.cell(r, 5, '=B%d*C%d*D%d' % (r, r, r)).number_format = USD4; r += 1
    ws.cell(r, 1, 'Subtotal equipos (EQ)').font = B; ws.cell(r, 5, '=SUM(E%d:E%d)' % (c0, r - 1)).number_format = USD4; rEQ = r; r += 2
    ci, u_ = (CI_C, U_C) if tipo == 'C' else (CI_S, U_S)
    ws.cell(r, 1, 'COSTO DIRECTO (CD = M + MO + EQ)').font = B; ws.cell(r, 5, '=E%d+E%d+E%d' % (rM, rMO, rEQ)).number_format = USD4; rCD = r; r += 1
    ws.cell(r, 1, 'Indirectos (% del CD)'); ws.cell(r, 4, '=' + ci).number_format = PCT; ws.cell(r, 5, '=D%d*E%d' % (r, rCD)).number_format = USD4; rCI = r; r += 1
    ws.cell(r, 1, 'Utilidad (% de CD + CI)'); ws.cell(r, 4, '=' + u_).number_format = PCT; ws.cell(r, 5, '=D%d*(E%d+E%d)' % (r, rCD, rCI)).number_format = USD4; rU = r; r += 1
    ws.cell(r, 1, 'PRECIO UNITARIO (USD sin IVA)').font = BW; ws.cell(r, 1).fill = AZ
    c = ws.cell(r, 5, '=ROUND(E%d+E%d+E%d,2)' % (rCD, rCI, rU)); c.font = B; c.fill = GR; c.number_format = USD; rPU = r
    r += 2
    ws.cell(r, 1, 'Material de cable (para la fórmula polinómica)'); ws.cell(r, 5, '=E%d' % cab_row if cab_row else 0).number_format = USD4; rCab = r
    APU[cod] = dict(desc=desc, uni=uni, PU="'%s'!$E$%d" % (cod, rPU), M="'%s'!$E$%d" % (cod, rM), MO="'%s'!$E$%d" % (cod, rMO),
                    EQ="'%s'!$E$%d" % (cod, rEQ), CD="'%s'!$E$%d" % (cod, rCD), CAB="'%s'!$E$%d" % (cod, rCab))

# ---------------- Cantidades (memoria de cálculo) ----------------
wc = wb.create_sheet('Cantidades', 1)
wc['A1'] = 'MEMORIA DE CÁLCULO DE CANTIDADES'; wc['A1'].font = T
wc['A2'] = 'Origen: capas del proyecto de QGIS (Despliegue_Fibra.qgz). Longitudes de ruta sin el factor de cable, que se aplica en el APU.'
head(wc, 4, ['Rubro', 'Descripción', 'Unidad', 'Fase 1', 'Fase 2', 'Origen del dato'], [8, 52, 9, 11, 11, 80])
Q = [('R01', 18606, 20492, 'Red_Fibra: long_m con hilos = 12 (distribución 14,363 + 14,722 m; troncal 4,243 + 5,770 m)'),
     ('R02', 487, 0, 'Red_Fibra: troncal con hilos = 24'),
     ('R03', 245, 0, 'Red_Fibra: troncal con hilos = 48'),
     ('R04', 17, 0, 'Red_Fibra: troncal con hilos = 96 (salida del PoP)'),
     ('R05', 16, 16, 'Mufas: tipo = sector, por fase'),
     ('R06', 17, 3, 'Mufas: tipo = derivacion, por fase (MG-03, MG-04 y MG-10 en fase 2)'),
     ('R07', 118, 122, 'Cajas_NAP_OpcionB por fase'),
     ('R08', 428, 502, 'Troncal: 2 hilos por sector en cada cable (166 / 236) + 9 por mufa de sector (1 entrada + 8 salidas) + 1 por caja NAP'),
     ('R09', 160, 160, '2 hilos de troncal + 8 hilos de distribución por sector'),
     ('R10', 678, 714, 'Red_Fibra + Postes_Red: 1,392 puntos (un punto por cable en cada poste que toca), contados por fase'),
     ('R11', 4, 3, 'Observaciones_Red: vano_largo (OB-02 a OB-05 en fase 1; OB-01, OB-06 y OB-07 en fase 2)'),
     ('R12', 76, 88, 'Observaciones_Red: puente (OB-15 Santa Lucía en fase 1; OB-16 Max Uhle en fase 2)'),
     ('R13', 1, 1, '16 puertos por fase (16 sectores por fase)'),
     ('R14', 16, 16, 'Un módulo por puerto PON encendido'),
     ('R15', 1, 0, 'Un router de borde'),
     ('R16', 1, 0, 'Un servidor de gestión'),
     ('R17', 1, 0, 'Un nodo PoP'),
     ]
QC = {}
for i, (cod, f1, f2, o) in enumerate(Q, 5):
    wc.cell(i, 1, cod); wc.cell(i, 2, APU[cod]['desc']); wc.cell(i, 3, APU[cod]['uni'])
    for j, v in ((4, f1), (5, f2)): c = wc.cell(i, j, v); c.fill = AM; c.number_format = '#,##0'
    wc.cell(i, 6, o); QC[cod] = ('Cantidades!$D$%d' % i, 'Cantidades!$E$%d' % i)
r = 5 + len(Q) + 1
wc.cell(r, 1, 'Altas de clientes (rubro R18)').font = B; r += 1
head(wc, r, ['Rubro', 'Descripción', 'Unidad', 'Año', 'Altas brutas', 'Origen del dato']); r += 1
ALT = {}
for y, n in ((1, 273), (2, 427), (3, 500)):
    wc.cell(r, 1, 'R18'); wc.cell(r, 2, APU['R18']['desc']); wc.cell(r, 3, 'u'); wc.cell(r, 4, y)
    c = wc.cell(r, 5, n); c.fill = AM; wc.cell(r, 6, 'Informe, Tabla de metas de captación'); ALT[y] = 'Cantidades!$E$%d' % r; r += 1

# ---------------- Presupuesto ----------------
wq = wb.create_sheet('Presupuesto', 1)
wq['A1'] = 'PRESUPUESTO REFERENCIAL DE CONSTRUCCIÓN (USD sin IVA)'; wq['A1'].font = T
head(wq, 3, ['Rubro', 'Descripción', 'Unidad', 'PU', 'Cant. fase 1', 'Cant. fase 2', 'Total fase 1', 'Total fase 2', 'Total'],
     [8, 54, 9, 11, 11, 11, 13, 13, 13])
GRUPOS = [('PLANTA EXTERNA', ['R01', 'R02', 'R03', 'R04', 'R05', 'R06', 'R07', 'R08', 'R09', 'R10', 'R11', 'R12']),
          ('CABECERA (NODO PoP)', ['R13', 'R14', 'R15', 'R16', 'R17'])]
r = 4; sub = []; PRow = {}
for g, cods in GRUPOS:
    wq.cell(r, 1, g).font = B; wq.cell(r, 1).fill = GR; r += 1; r0 = r
    for cod in cods:
        wq.cell(r, 1, cod); wq.cell(r, 2, APU[cod]['desc']); wq.cell(r, 3, APU[cod]['uni'])
        wq.cell(r, 4, '=' + APU[cod]['PU']).number_format = USD
        wq.cell(r, 5, '=' + QC[cod][0]).number_format = '#,##0'; wq.cell(r, 6, '=' + QC[cod][1]).number_format = '#,##0'
        wq.cell(r, 7, '=D%d*E%d' % (r, r)).number_format = USD; wq.cell(r, 8, '=D%d*F%d' % (r, r)).number_format = USD
        wq.cell(r, 9, '=G%d+H%d' % (r, r)).number_format = USD; PRow[cod] = r; r += 1
    wq.cell(r, 2, 'Subtotal ' + g.lower()).font = B
    for col in 'GHI': c = wq.cell(r, ' GHI'.index(col) + 6, '=SUM(%s%d:%s%d)' % (col, r0, col, r - 1)); c.font = B; c.number_format = USD
    sub.append(r); r += 2
wq.cell(r, 2, 'SUBTOTAL CONSTRUCCIÓN').font = B
for col in 'GHI': c = wq.cell(r, ' GHI'.index(col) + 6, '=' + '+'.join('%s%d' % (col, s) for s in sub)); c.font = B; c.number_format = USD
rS = r; r += 1
wq.cell(r, 2, 'IVA')
for col in 'GHI': wq.cell(r, ' GHI'.index(col) + 6, '=%s%d*%s' % (col, rS, IVA)).number_format = USD
r += 1; wq.cell(r, 2, 'TOTAL CON IVA').font = B
for col in 'GHI': c = wq.cell(r, ' GHI'.index(col) + 6, '=%s%d+%s%d' % (col, rS, col, r - 1)); c.font = B; c.fill = GR; c.number_format = USD
rT = r; r += 1
wq.cell(r, 2, 'Contingencia (5 % del subtotal, sin IVA; reserva aparte del presupuesto)')
for col in 'GHI': wq.cell(r, ' GHI'.index(col) + 6, '=%s%d*0.05' % (col, rS)).number_format = USD
rC = r; r += 3
wq.cell(r, 1, 'COSTO DE ALTAS DE CLIENTES (acometida y ONT, rubro R18)').font = B; r += 1
head(wq, r, ['Rubro', 'Descripción', 'Unidad', 'PU', 'Año', 'Altas', 'Total sin IVA']); r += 1; ra0 = r
for y in (1, 2, 3):
    wq.cell(r, 1, 'R18'); wq.cell(r, 2, APU['R18']['desc']); wq.cell(r, 3, 'u'); wq.cell(r, 4, '=' + APU['R18']['PU']).number_format = USD
    wq.cell(r, 5, y); wq.cell(r, 6, '=' + ALT[y]); wq.cell(r, 7, '=D%d*F%d' % (r, r)).number_format = USD; r += 1
wq.freeze_panes = 'A4'

# ---------------- Cronograma valorado ----------------
wv = wb.create_sheet('Cronograma_valorado', 2)
wv['A1'] = 'CRONOGRAMA VALORADO (USD sin IVA, por periodos de 4 semanas)'; wv['A1'].font = T
wv['A2'] = 'Semanas según el diagrama de Gantt del informe (actividad entre paréntesis). El monto de cada rubro se reparte de forma uniforme en sus semanas.'
NP = 18  # 18 periodos de 4 semanas = 72 semanas
head(wv, 4, ['Rubro', 'Fase', 'Actividad (semanas)', 'Monto'] + ['P%d\nS%d-%d' % (p + 1, 4 * p, 4 * p + 4) for p in range(NP)],
     [8, 6, 30, 12] + [9.5] * NP)
tr12 = 4243 / 18606; tr12b = 5770 / 20492
# (rubro, fase, fracción del total de esa fase, etiqueta, semana inicio, semana fin)
V = [('R17', 1, 1, 'L PoP (4-7)', 4, 7), ('R13', 1, 1, 'M cabecera (15-17)', 15, 17), ('R14', 1, 1, 'M cabecera (15-17)', 15, 17),
     ('R15', 1, 1, 'M cabecera (15-17)', 15, 17), ('R16', 1, 1, 'M cabecera (15-17)', 15, 17),
     ('R01', 1, tr12, 'N troncal (12-14)', 12, 14), ('R02', 1, 1, 'N troncal (12-14)', 12, 14), ('R03', 1, 1, 'N troncal (12-14)', 12, 14),
     ('R04', 1, 1, 'N troncal (12-14)', 12, 14), ('R06', 1, 1, 'N troncal (12-14)', 12, 14), ('R12', 1, 1, 'N troncal (12-14)', 12, 14),
     ('R01', 1, 1 - tr12, 'O distribución (12-17)', 12, 17), ('R05', 1, 1, 'O distribución (12-17)', 12, 17), ('R07', 1, 1, 'O distribución (12-17)', 12, 17),
     ('R10', 1, 1, 'O distribución (12-17)', 12, 17), ('R11', 1, 1, 'O distribución (12-17)', 12, 17),
     ('R08', 1, 1, 'P empalmes (17-19)', 17, 19), ('R09', 1, 1, 'Q pruebas (19-21)', 19, 21),
     ('R01', 2, 1, 'Y tendido fase 2 (59-65)', 59, 65), ('R05', 2, 1, 'Y tendido fase 2 (59-65)', 59, 65), ('R06', 2, 1, 'Y tendido fase 2 (59-65)', 59, 65),
     ('R07', 2, 1, 'Y tendido fase 2 (59-65)', 59, 65), ('R10', 2, 1, 'Y tendido fase 2 (59-65)', 59, 65), ('R11', 2, 1, 'Y tendido fase 2 (59-65)', 59, 65),
     ('R12', 2, 1, 'Y tendido fase 2 (59-65)', 59, 65),
     ('R08', 2, 1, 'Z empalmes y pruebas (65-68)', 65, 68), ('R09', 2, 1, 'Z empalmes y pruebas (65-68)', 65, 68),
     ('R13', 2, 1, 'Z empalmes y pruebas (65-68)', 65, 68), ('R14', 2, 1, 'Z empalmes y pruebas (65-68)', 65, 68)]
r = 5
for cod, fa, fr, et, s0, s1 in V:
    pr = PRow[cod]; col = 'G' if fa == 1 else 'H'
    wv.cell(r, 1, cod); wv.cell(r, 2, fa); wv.cell(r, 3, et)
    wv.cell(r, 4, '=Presupuesto!%s%d*%s' % (col, pr, round(fr, 6))).number_format = USD
    dur = s1 - s0
    for p in range(NP):
        a, b = 4 * p, 4 * p + 4; ov = max(0, min(b, s1) - max(a, s0))
        if ov: wv.cell(r, 5 + p, '=$D%d*%s' % (r, round(ov / dur, 6))).number_format = '#,##0'
    r += 1
wv.cell(r, 3, 'Total del periodo').font = B
wv.cell(r, 4, '=SUM(D5:D%d)' % (r - 1)).number_format = USD
for p in range(NP):
    c = L(5 + p); x = wv.cell(r, 5 + p, '=SUM(%s5:%s%d)' % (c, c, r - 1)); x.font = B; x.number_format = '#,##0'
r += 1; wv.cell(r, 3, 'Acumulado').font = B
for p in range(NP):
    c = L(5 + p); prev = L(4 + p)
    x = wv.cell(r, 5 + p, '=%s%d' % (c, r - 1) if p == 0 else '=%s%d+%s%d' % (prev, r, c, r - 1)); x.number_format = '#,##0'
r += 1; wv.cell(r, 3, 'Control: diferencia con el presupuesto')
wv.cell(r, 4, '=D%d-Presupuesto!I%d' % (r - 2, rS)).number_format = USD
wv.freeze_panes = 'E5'

# ---------------- Fórmula polinómica ----------------
wf = wb.create_sheet('Formula_polinomica', 3)
wf['A1'] = 'FÓRMULA POLINÓMICA DE REAJUSTE (obra de planta externa, rubros R01 a R12)'; wf['A1'].font = T
wf['A2'] = 'Pr = Po × (p1·B1/Bo + p2·C1/Co + p3·D1/Do + p4·E1/Eo + px·X1/Xo); los coeficientes salen del costo directo de cada rubro × cantidad total.'
head(wf, 4, ['Componente', 'Símbolo', 'Monto CD (USD)', 'Coeficiente p', 'Índice sugerido (INEC)'], [40, 9, 16, 14, 50])
PE = [c for c in GRUPOS[0][1]]
def sp(key):
    return '+'.join('%s*(Presupuesto!E%d+Presupuesto!F%d)' % (APU[c][key], PRow[c], PRow[c]) for c in PE)
comp = [('Mano de obra', 'B', '=' + sp('MO'), 'Salarios de la cuadrilla tipo (Contraloría)'),
        ('Cable de fibra óptica', 'C', '=' + sp('CAB'), 'IPCO: cables y conductores'),
        ('Herrajes, cajas y accesorios', 'D', '=(' + sp('M') + ')-C6', 'IPCO: materiales metálicos y accesorios'),
        ('Equipo y transporte', 'E', '=' + sp('EQ'), 'IPCO: equipo y maquinaria de construcción')]
for i, (n, s_, f, ix) in enumerate(comp, 5):
    wf.cell(i, 1, n); wf.cell(i, 2, s_); wf.cell(i, 3, f).number_format = USD
    wf.cell(i, 4, '=ROUND(C%d/$C$9,3)' % i).number_format = '0.000'; wf.cell(i, 5, ix)
wf.cell(9, 1, 'Total costo directo de planta externa').font = B; wf.cell(9, 3, '=SUM(C5:C8)').number_format = USD
wf.cell(9, 4, '=SUM(D5:D8)').number_format = '0.000'
wf['A11'] = 'Control: los coeficientes deben sumar 1.000 (ajustar el mayor si el redondeo da 0.999 o 1.001).'

# ---------------- Resumen ----------------
wr = wb.create_sheet('Resumen', 0)
wr['A1'] = 'APU Y PRESUPUESTO REFERENCIAL — RED FTTH XGS-PON, CUENCA'; wr['A1'].font = Font(bold=True, size=15)
wr['A2'] = 'Proyecto de la materia de Planificación. Valores en USD; los precios marcados "Por cotizar" en la hoja Insumos deben reemplazarse por cotizaciones.'
head(wr, 4, ['Concepto', 'Fase 1', 'Fase 2', 'Total'], [46, 15, 15, 15])
lin = [('Planta externa', sub[0]), ('Cabecera (Nodo PoP)', sub[1]), ('Subtotal construcción', rS), ('Total con IVA', rT), ('Contingencia (5 %, sin IVA, aparte)', rC)]
for i, (n, rr) in enumerate(lin, 5):
    wr.cell(i, 1, n)
    for j, col in enumerate('GHI', 2): wr.cell(i, j, '=Presupuesto!%s%d' % (col, rr)).number_format = USD
    if i >= 7: wr.cell(i, 1).font = B
wr['A11'] = 'Costo por alta de cliente (R18, sin IVA)'; wr['B11'] = '=' + APU['R18']['PU']; wr['B11'].number_format = USD
wr['A13'] = 'Hojas del libro'; wr['A13'].font = B
hojas = [('Presupuesto', 'Cantidades × PU por fase, con IVA, y costo de altas de clientes'),
         ('Cantidades', 'Memoria de cálculo: origen de cada cantidad en las capas de QGIS'),
         ('Cronograma_valorado', 'Presupuesto repartido en periodos de 4 semanas según el Gantt'),
         ('Formula_polinomica', 'Coeficientes de reajuste a partir de los APU'),
         ('Parametros', 'Indirectos, utilidad, IVA, herramienta menor y factor de cable'),
         ('Mano_de_obra', 'Costo horario real (SBU 2026) y jornales por categoría'),
         ('Insumos', 'Banco de precios con estado y fuente de cada precio'),
         ('R01 a R18', 'Un APU por rubro, formato del curso: materiales, mano de obra, equipos, CD, CI, U y PU')]
for i, (h, d) in enumerate(hojas, 14): wr.cell(i, 1, h).font = B; wr.cell(i, 2, d)
wb.save(OUT + 'APU_Presupuesto_FTTH.xlsx')
print('ok', OUT + 'APU_Presupuesto_FTTH.xlsx')
