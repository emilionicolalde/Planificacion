# Recorta las seis figuras de la red (sin leyenda) y arma una leyenda única en franja, para mostrarlas en una sola hoja del informe.
# Uso: uv run --no-project --with pillow python -I figuras_red_hoja.py   (después de figuras_red.py)
from PIL import Image

I = '/home/emilio/Escritorio/Planificacion/Proyecto_FTTH/Informe/Informe_Final/CajamarcaNicolalde_Entregable1_PDPT/Imgs/'
im = lambda n: Image.open(I + n).convert('RGB')
MAPA = (32, 32, 1811, 1779)                      # marco del mapa en las láminas de 2519 x 1811


def con_escala(l, caja, ancho):
    m = l.crop(caja); e = l.crop((1855, 1570, 1855 + ancho, 1680)); n = l.crop((2360, 1415, 2470, 1550))
    w = Image.new('RGB', (e.width + n.width + 30, 145), 'white'); w.paste(e, (10, 18)); w.paste(n, (e.width + 20, 5))
    m.paste(w, (m.width - w.width - 14, m.height - w.height - 14)); return m


for k in ('General', 'NO', 'NE', 'SO', 'SE'):
    con_escala(im('Red_Final_%s.png' % k), MAPA, 545 if k == 'General' else 435).save(I + 'Red_Mapa_%s.jpg' % k, quality=88)
im('Red_Fibra_Detalle.png').crop((140, 0, 1107, 950)).save(I + 'Red_Mapa_Detalle.jpg', quality=92)

l = im('Red_Final_NO.png'); x = 1845
# (y inicial, y final, ancho, columna, desplazamiento vertical): cables en dos columnas, mufas, observaciones, postes y nodo
F = Image.new('RGB', (2600, 240), 'white'); cx = 0
for a, b, w, dy in ((150, 340, 345, 0), (340, 485, 545, 45), (495, 690, 450, 0), (700, 937, 610, 0), (937, 1045, 560, 45)):
    F.paste(l.crop((x, a, x + w, b)), (cx, dy)); cx += w + 20
F.save(I + 'Red_Leyenda.png')
