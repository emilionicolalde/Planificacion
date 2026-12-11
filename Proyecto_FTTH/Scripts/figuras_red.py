# Figuras del despliegue final de la red de fibra (Opción B) para el informe.
# Ejecutar dentro de QGIS (consola Python o MCP): exec(open(ruta).read())
# Genera láminas con mapa, leyenda, escala y norte en Imgs/ del informe.
from qgis.core import *
from qgis.PyQt.QtCore import QSize
from qgis.PyQt.QtGui import QColor, QFont

P = QgsProject.instance()
IMGS = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Informe/Informe_Final/CajamarcaNicolalde_Entregable1_PDPT/Imgs/'
L = lambda n: P.mapLayersByName(n)[0]


def etiquetas_obs(tam=9):
    ob = L('Observaciones_Red')
    s = QgsPalLayerSettings(); s.fieldName = 'codigo'
    s.placement = Qgis.LabelPlacement.AroundPoint; s.dist = 1.2
    f = QgsTextFormat(); f.setFont(QFont('Sans', tam, QFont.Weight.Bold)); f.setSize(tam); f.setColor(QColor('#7a0000'))
    b = QgsTextBufferSettings(); b.setEnabled(True); b.setSize(1.0); b.setColor(QColor('white')); f.setBuffer(b)
    s.setFormat(f); s.priority = 10
    ob.setLabeling(QgsVectorLayerSimpleLabeling(s)); ob.setLabelsEnabled(True)


def lamina(nombre, extent, capas, leyenda, mufas_lbl=True, ancho=320, alto=230):
    mm = L('Mufas'); mm.setLabelsEnabled(mufas_lbl)
    lay = QgsPrintLayout(P); lay.initializeDefaults(); lay.setName('tmp_' + nombre)
    pg = lay.pageCollection().page(0); pg.setPageSize(QgsLayoutSize(ancho, alto))
    mw = alto - 8 + 4  # mapa cuadrado; el resto es la columna de leyenda
    m = QgsLayoutItemMap(lay); m.attemptMove(QgsLayoutPoint(4, 4)); m.attemptResize(QgsLayoutSize(mw, alto - 8))
    m.setCrs(QgsCoordinateReferenceSystem('EPSG:32717'))
    m.setLayers(capas); m.setKeepLayerSet(True)
    m.zoomToExtent(extent); m.setFrameEnabled(True); lay.addLayoutItem(m)
    lg = QgsLayoutItemLegend(lay); lg.setLinkedMap(m); lg.setAutoUpdateModel(False)
    root = QgsLayerTree()
    TIT = {'Red_Fibra': 'Cables de fibra', 'Mufas': 'Mufas y mangas', 'Observaciones_Red': 'Observaciones de obra',
           'Postes_Red': 'Postes CENTROSUR ocupados', 'Nodo_PoP': 'Nodo PoP (OLT)', 'Cajas_NAP_OpcionB': 'Cajas NAP'}
    for c in leyenda:
        n = root.addLayer(c); n.setUseLayerName(False); n.setName(TIT.get(c.name(), c.name()))
    lg.model().setRootGroup(root); lg.setTitle('Leyenda')
    lg.setSymbolWidth(6); lg.setSymbolHeight(3.5)
    lg.attemptMove(QgsLayoutPoint(mw + 8, 6)); lay.addLayoutItem(lg)
    sb = QgsLayoutItemScaleBar(lay); sb.setLinkedMap(m); sb.setStyle('Single Box')
    sb.setUnits(Qgis.DistanceUnit.Meters); sb.setUnitLabel('m'); sb.setNumberOfSegments(2); sb.setNumberOfSegmentsLeft(0)
    sb.setUnitsPerSegment(100 if extent.width() < 1400 else 250)
    sb.attemptMove(QgsLayoutPoint(mw + 10, alto - 30)); lay.addLayoutItem(sb)
    na = QgsLayoutItemPicture(lay); na.setPicturePath(QgsApplication.svgPaths()[0] + 'arrows/NorthArrow_02.svg')
    na.attemptMove(QgsLayoutPoint(mw + 75, alto - 52)); na.attemptResize(QgsLayoutSize(14, 18)); lay.addLayoutItem(na)
    ex = QgsLayoutExporter(lay); st = QgsLayoutExporter.ImageExportSettings(); st.dpi = 200
    r = ex.exportToImage(IMGS + nombre, st)
    return r


hib = L('Google Hibrid'); zona = L('Zona_cobertura'); pop = L('Nodo_PoP')
rf, mf, ob, pr = L('Red_Fibra'), L('Mufas'), L('Observaciones_Red'), L('Postes_Red')
nap = L('Cajas_NAP_OpcionB')
etiquetas_obs()
E = QgsRectangle(723380, 9678120, 725390, 9680100)
ley = [rf, mf, ob, pr, pop]
res = {}
# 1. Vista general del despliegue completo
res['Red_Final_General.png'] = lamina('Red_Final_General.png', E, [ob, pop, mf, rf, pr, zona, hib], ley)
# 2-5. Cuadrantes (con solape de ~60 m)
cx, cy = (E.xMinimum() + E.xMaximum()) / 2, (E.yMinimum() + E.yMaximum()) / 2
cuad = {'NO': QgsRectangle(E.xMinimum(), cy - 60, cx + 60, E.yMaximum()),
        'NE': QgsRectangle(cx - 60, cy - 60, E.xMaximum(), E.yMaximum()),
        'SO': QgsRectangle(E.xMinimum(), E.yMinimum(), cx + 60, cy + 60),
        'SE': QgsRectangle(cx - 60, E.yMinimum(), E.xMaximum(), cy + 60)}
# Copia temporal de las NAP con un solo símbolo, para que la leyenda no liste los 32 sectores
napf = nap.clone(); napf.setName('Cajas NAP (splitter 1:4)')
sym = QgsMarkerSymbol.createSimple({'name': 'square', 'color': '#ffffff', 'outline_color': '#1a1a1a', 'outline_width': '0.35', 'size': '2.0'})
napf.setRenderer(QgsSingleSymbolRenderer(sym))
P.addMapLayer(napf, False)
try:
    for k, r in cuad.items():
        n = 'Red_Final_%s.png' % k
        res[n] = lamina(n, r, [ob, pop, mf, napf, rf, pr, zona, hib], [rf, mf, napf, ob, pr, pop])
finally:
    P.removeMapLayer(napf.id())
print(res)
