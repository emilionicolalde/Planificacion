# Efecto en el VAN de ofrecer televisión por internet con el plan ajustado (Tabla "Efecto de la televisión por internet" del informe).
# Reproduce el modelo de rentabilidad.py de forma independiente: 10 años, tasa del 12 %, contingencia del 5 %.
# Uso: python3 -I tv_por_internet.py
SAL = dict(GG=1200, JT=1000, AA=600, NOC=700, TI=550, EV=500, AC=482)
PERS = [dict(GG=1, JT=1, AA=1, TI=2, AC=1), dict(GG=1, JT=1, AA=1, TI=2, EV=1, AC=1), dict(GG=1, JT=1, AA=1, NOC=1, TI=2, EV=1, AC=1)]
CLI, AMPL = [250, 600, 960, 1200, 1400, 1500] + [1600] * 4, {4: 19000, 6: 11000}


def nomina(y): return sum(SAL[k] * n for k, n in PERS[min(y, 3) - 1].items()) * 1.35


def van(ingreso_medio=21.0, tv_precio=0.0, tv_costo=0.0, tv_adopcion=0.0, r=0.12, cont=0.05):
    inv = {0: 99302 * (1 + cont) + 3000 + 3 * nomina(1)}; flujo = [-inv[0]]; perdidas = 0
    for y in range(1, 11):
        p, c = (CLI[y - 2] if y > 1 else 0), CLI[y - 1]; m = (p + c) / 2
        ing = m * 12 * (ingreso_medio + tv_adopcion * tv_precio)
        gasto = nomina(y) * 12 + 10 * c * 0.30 * 12 + 8.83 * (559 if y == 1 else 1126) + 1800 * 12 + 0.06 * ing + 0.02 * 192439 + m * 12 * tv_adopcion * tv_costo
        inv[y] = 129.96 * (c - p + 0.18 * m * 0.5) + AMPL.get(y, 0) + (93137 * (1 + cont) if y == 1 else 0)
        u = ing - gasto - sum(inv[k] for k in range(y)) / 10
        base = max(0, u - perdidas); perdidas = max(0, perdidas - u)
        flujo.append(ing - gasto - base * (0.15 + 0.85 * 0.25) - inv[y])
    flujo[10] += sum(v * k / 10 for k, v in inv.items())
    return sum(f / (1 + r) ** i for i, f in enumerate(flujo))


def equilibrio(**k):
    a, b = 15, 40
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if van(m, **k) < 0 else (a, m)
    return a


if __name__ == '__main__':
    base, costo = van(), 0.8 * 5.21          # 5.99 USD con IVA = 5.21 sin IVA; 20 % de descuento supuesto
    for n, k in (('sin televisión', {}), ('gratis para todos', dict(tv_costo=costo, tv_adopcion=1)),
                 ('3 USD más para todos', dict(tv_precio=3, tv_costo=costo, tv_adopcion=1)), ('opcional, 30 %', dict(tv_precio=5.21, tv_costo=costo, tv_adopcion=.3))):
        print(f'{n:22s} VAN {van(**k):10,.0f}  cambio {van(**k) - base:10,.0f}  ingreso medio de equilibrio {equilibrio(**k):.2f}')
