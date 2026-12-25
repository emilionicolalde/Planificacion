<!-- GENERADO desde main.tex con Scripts/tex_a_md.py: no editar a mano (main.tex es la fuente).
     Marcas: ⟦ref:label⟧ = \ref, ⟦cite:clave⟧ = \cite, ⟦bib:clave⟧ = \bibitem.
     Portada, preámbulo y estilos viven solo en main.tex. Unidades: en el .tex van con \SI{}{}.
     Etiquetas existentes: sec:resumen, tab:trazabilidad, sec:zona, fig:zona, fig:zona_ampliada, tab:zonas, fig:domicilios, fig:postes, tab:competencia, tab:demanda, sec:encuesta, sec:comercializacion, tab:planes, tab:captacion, sec:tv, tab:tv, tab:wan, fig:splitters, sec:nap, tab:opciones_nap, fig:nap_a, fig:nap_b, sec:fases, tab:fases, fig:fases, sec:norma_aerea, tab:matriz_ambiental, tab:pma, fig:topologia, fig:presupuesto_optico, sec:componentes, tab:tecnologias, tab:componentes, tab:modelos, fig:equipos, sec:ruteo, tab:objetivos_red, fig:red_fibra, fig:red_detalle, fig:red_no, fig:red_ne, fig:red_so, fig:red_se, fig:red_leyenda, tab:materiales_red, sec:observaciones, tab:observaciones, sec:presupuesto, tab:volumenes, tab:apu_resumen, tab:presupuesto, sec:cronograma, tab:cronograma, fig:gantt, tab:valorado, sec:organigrama, fig:organigrama, tab:funciones, sec:operacion, fig:alta, tab:sla, tab:kpi, sec:rentabilidad, tab:personal, tab:flujo_base, tab:flujo_ajustado, tab:escenarios, fig:flujo, tab:sensibilidad, sec:anexo_apu, tab:apu_r01, tab:apu_r02, tab:apu_r03, tab:apu_r04, tab:apu_r05, tab:apu_r06, tab:apu_r07, tab:apu_r08, tab:apu_r09, tab:apu_r10, tab:apu_r11, tab:apu_r12, tab:apu_r13, tab:apu_r14, tab:apu_r15, tab:apu_r16, tab:apu_r17, tab:apu_r18 -->

# Plan de Gestión del Proyecto (Metodología PMI)

El presente documento define la planificación integral del proyecto bajo el marco de buenas prácticas del PMBOK ⟦cite:pmbok⟧, garantizando la coherencia entre sus 10 áreas de conocimiento y estableciendo líneas base estrictamente trazables a la Estructura de Desglose del Trabajo (EDT/WBS).

## Acta de Constitución del Proyecto (Project Charter)

<table>
<caption>Resumen del Acta de Constitución</caption>
<thead>
<tr>
<th style="text-align: left;"><strong><strong>Nombre del Proyecto</strong></strong></th>
<th style="text-align: left;">Diseño e Implementación de ISP FTTH (1000 clientes) en Cuenca.</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong><strong>Justificación</strong></strong></td>
<td style="text-align: left;">Proveer conectividad de banda ancha (FTTH XGS-PON) en áreas urbanas y periurbanas de Cuenca, cumpliendo con ARCOTEL y la normativa local (GAD, CENTROSUR), para atender a 1,000 clientes dentro de una zona de cobertura de aproximadamente 7,600 viviendas, con un plan de negocios rentable.</td>
</tr>
<tr>
<td style="text-align: left;"> <strong><strong>Objetivos (SMART)</strong></strong></td>
<td style="text-align: left;"><strong>Alcance:</strong> Diseñar red lógica/física y modelo de negocio para 1,000 clientes.<br />
<strong>Tiempo:</strong> Entregar el expediente técnico y financiero en 16 semanas.<br />
<strong>Costos:</strong> Diseñar una infraestructura que logre viabilidad financiera (VAN <span class="math inline"> &gt; 0</span>) con unos 1,000 clientes activos al año 3 (960 según la capacidad de la red presupuestada, penetración del 13%). <em>Estado: no se cumple con los supuestos actuales. El VAN es de <span class="math inline">−447, 728</span> USD en el plan actual y de <span class="math inline">−51, 370</span> USD en el ajustado, que solo llega a VAN <span class="math inline"> &gt; 0</span> con un ingreso medio de al menos 22.22 USD al mes por cliente (Sección ⟦ref:sec:rentabilidad⟧).</em></td>
</tr>
<tr>
<td style="text-align: left;"> <strong><strong>Director de Proyecto</strong></strong></td>
<td style="text-align: left;">Erick Cajamarca / Emilio Nicolalde / Diego Portilla.</td>
</tr>
</tbody>
</table>

## Estructura de Desglose del Trabajo (EDT/WBS)

Para garantizar la trazabilidad, el proyecto se descompone en los siguientes paquetes de trabajo jerárquicos:

- **1.0 Gestión del Proyecto PMI:** 1.1 Acta de constitución, 1.2 Planes subsidiarios, 1.3 Control y Cierre.

- **2.0 Estudios Previos y Legal:** 2.1 Delimitación de zona y demanda, 2.2 Tramitología ARCOTEL (Registro SAI), 2.3 Permisos GAD/Ambientales.

- **3.0 Ingeniería y Diseño Técnico:** 3.1 Red lógica (IPv4/v6, ASN), 3.2 Red física, dimensionamiento de tráfico y ODN (proyecto QGIS).

- **4.0 Costos e Implementación:** 4.1 Volúmenes de obra, 4.2 Análisis de Precios Unitarios (APU), 4.3 Cronograma valorado.

- **5.0 Negocio y Operación:** 5.1 Organigrama y procesos, 5.2 Rentabilidad (VAN/TIR), 5.3 Plan de negocios.

## Trazabilidad de Líneas Base (Alcance, Tiempo y Costo)

En coherencia con la Guía del PMBOK, la Tabla ⟦ref:tab:trazabilidad⟧ demuestra la integración matemática y temporal de las tres líneas base respecto a cada paquete de la EDT.

<div id="tab:trazabilidad">

<table>
<caption>Matriz de trazabilidad de Líneas Base vs. EDT.</caption>
<thead>
<tr>
<th style="text-align: center;"><p><strong>Cod. EDT</strong></p></th>
<th style="text-align: left;"><strong>Línea Base del Alcance (Entregable)</strong></th>
<th style="text-align: center;"><strong>Línea Base del Cronograma</strong></th>
<th style="text-align: left;"><strong>Línea Base de Costos (Asignación)</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><strong>1.0</strong></td>
<td style="text-align: left;">Expediente de gestión PMI (Planes).</td>
<td style="text-align: center;">Semana 1 y control continuo</td>
<td style="text-align: left;">Horas-hombre (Consultoría de Gestión).</td>
</tr>
<tr>
<td style="text-align: center;"><strong>2.0</strong></td>
<td style="text-align: left;">Estudio de mercado y matriz de cumplimiento regulatorio.</td>
<td style="text-align: center;">Semanas 2 - 5</td>
<td style="text-align: left;">Costos de levantamiento topográfico y tasas de ARCOTEL (Registro SAI).</td>
</tr>
<tr>
<td style="text-align: center;"><strong>3.0</strong></td>
<td style="text-align: left;">Memoria técnica, dimensionamiento de tráfico, proyecto QGIS y láminas PDF.</td>
<td style="text-align: center;">Semanas 6 - 10</td>
<td style="text-align: left;">Horas de ingeniería de diseño y licenciamiento de software.</td>
</tr>
<tr>
<td style="text-align: center;"><strong>4.0</strong></td>
<td style="text-align: left;">Presupuesto referencial y especificaciones técnicas.</td>
<td style="text-align: center;">Semanas 11 - 13</td>
<td style="text-align: left;">OPEX/CAPEX: Cotización de fibra, equipos XGS-PON y arrendamiento a CENTROSUR.</td>
</tr>
<tr>
<td style="text-align: center;"><strong>5.0</strong></td>
<td style="text-align: left;">Plan de negocios, flujo de caja y manual de operaciones.</td>
<td style="text-align: center;">Semanas 13 - 16</td>
<td style="text-align: left;">Costos financieros y administrativos operativos.</td>
</tr>
</tbody>
</table>

</div>

## Desarrollo de los 10 Planes Subsidiarios

Los planes han sido formulados bajo un principio de interdependencia y coherencia integral:

1.  **Gestión del Alcance:** Definido estrictamente por el Diccionario de la EDT. Los cambios en cobertura (ej. agregar más manzanas) requerirán aprobación mediante el Plan de Integración.

2.  **Gestión del Cronograma:** Se controla con los 4 hitos de revisión obligatorios, que coinciden con las entregas del curso: Entrega 1 (5 al 11 de octubre de 2026), Entrega 2 (2 al 8 de noviembre), Entrega 3 (4 al 6 de diciembre) y entrega final con sustentación (1 al 3 de enero de 2027). Se vincula con el Plan de Recursos para evitar sobrecarga en las semanas 6 a 10 (diseño técnico).

3.  **Gestión de los Costos:** Establece la estimación ascendente (desde el rubro más pequeño en APUs hasta el presupuesto total). Incorpora una reserva de contingencia del 5% del costo de construcción (9,622 USD), separada del presupuesto, para cubrir los eventos del Plan de Riesgos (Sección ⟦ref:sec:presupuesto⟧).

4.  **Gestión de la Calidad:** Asegura que el paquete EDT 3.0 cumpla la norma ARCOTEL y los parámetros de atenuación óptica en la red XGS-PON. Los diseños pasarán por una revisión de pares antes de la entrega final.

5.  **Gestión de los Recursos:** Define roles (Director de Proyecto, Especialista Planta Externa, Analista Financiero). Se alinea con el Cronograma para garantizar disponibilidad en los hitos críticos.

6.  **Gestión de las Comunicaciones:** Establece el flujo de información. Se generarán reportes ejecutivos para el "Cliente/Inversor" y actas técnicas tras cada hito de revisión.

7.  **Gestión de los Riesgos:** Matriz dinámica. *Riesgo principal:* Que el GAD apruebe la propuesta de ordenanza de CENTROSUR sobre cableado aéreo (Sección ⟦ref:sec:norma_aerea⟧) y exija soterrar la red donde exista factibilidad técnica. *Respuesta:* Impacta directamente al Plan de Costos (aumentando CAPEX civil) y al Plan de Alcance (modificando planos).

8.  **Gestión de las Adquisiciones:** Regula el paquete EDT 4.0. Se exigirán cotizaciones de 2 proveedores para OLTs/ONUs y tránsito IP mayorista, evaluando no solo precio sino Acuerdos de Nivel de Servicio (SLA).

9.  **Gestión de los Interesados:** Mapeo de poder/interés. Actores clave: ARCOTEL (Alta influencia normativa), CENTROSUR (Dueño de infraestructura aérea) y usuarios de la zona delimitada.

10. **Gestión de la Integración:** Funciona como el cerebro del proyecto. Unifica los 9 planes anteriores y administra el Control Integrado de Cambios, asegurando que un impacto en la red (Alcance) actualice automáticamente los Costos y el Cronograma.

# Selección y Delimitación de la Zona

La delimitación de la zona se realizó mediante un análisis geoespacial en QGIS, cruzando tres fuentes: la red vial de OpenStreetMap, las huellas de edificaciones detectadas sobre imágenes satelitales y la postería de distribución de CENTROSUR. El objetivo fue verificar que el polígono de cobertura contenga suficientes viviendas para alcanzar la meta de 1,000 clientes con una penetración de mercado realista.

## Zona Inicial Evaluada

La primera propuesta correspondía al polígono delimitado por las avenidas **Max Uhle, González Suárez, Rayoloma y Pumapungo** (Figura ⟦ref:fig:zona⟧), que engloba el Barrio La Policía, la Ciudadela El Cisne y el sector de las Lavadoras de Monay.

<figure id="fig:zona" data-latex-placement="htbp">
<img src="Imgs/Zona_Trabajar.png" style="width:80.0%" />
<figcaption>Zona inicial evaluada (área sombreada entre Av. Max Uhle, González Suárez, Rayoloma y Pumapungo). Las marcas rojas indican infraestructura preexistente.</figcaption>
</figure>

El análisis de este polígono arrojó los resultados de la Tabla ⟦ref:tab:zonas⟧: unas 49 ha con aproximadamente 1,460 viviendas estimadas. Una parte importante de su superficie la ocupan usos no residenciales (predio de la Empresa Eléctrica Regional Centro Sur, áreas verdes de Barrio Kevin, centro comercial de Monay, parques y escuelas). Con una captación del 10 al 25%, valores habituales para un operador entrante en un mercado urbano con competidores establecidos, esta zona aportaría entre 150 y 370 clientes. Alcanzar 1,000 clientes exigiría una penetración cercana al 70%, lo cual no es viable. Por esta razón se decidió ampliar la zona de cobertura.

## Metodología de Análisis Geoespacial

- **Red vial y límites:** Las geometrías de las avenidas y de la Circunvalación Sur se obtuvieron de OpenStreetMap ⟦cite:osm⟧ mediante el servicio Nominatim.

- **Edificaciones:** Se emplearon las huellas de edificios del conjunto *Global ML Building Footprints* de Microsoft ⟦cite:msbuildings⟧, extraídas automáticamente de imágenes satelitales. Debido a que en Cuenca predominan las viviendas adosadas, el modelo agrupa con frecuencia de 3 a 5 casas en un solo polígono. Para corregirlo, el número de viviendas de cada edificación se estimó como $`n = \max\left(1, \operatorname{round}(A/110\,\text{m}^2)\right)`$, donde $`A`$ es el área de la huella y 110 m<sup>2</sup> es el área típica de una vivienda del sector. Las edificaciones mayores a 1500 m<sup>2</sup> se clasificaron como no residenciales (galpones, colegios, instituciones) y no se contabilizaron.

- **Domicilios:** A partir de cada edificación se generaron $`n`$ puntos distribuidos a lo largo de su eje mayor, obteniendo una capa con un punto por vivienda estimada (Figura ⟦ref:fig:domicilios⟧). Esta capa servirá para asignar los domicilios a las cajas NAP en la fase de diseño de la ODN.

- **Postería:** La ubicación de los postes se obtuvo de la capa pública *Poste* del servicio de redes de distribución del geoportal de CENTROSUR ⟦cite:centrosur_geo⟧, que incluye el código de cada elemento. Como esta capa contiene también postes de alumbrado en parques e interiores de manzana, no aptos para el tendido de la red, se clasificaron según su ubicación. En la parte central de la zona se usó una detección automática sobre imágenes georreferenciadas del mismo geoportal: se identificaron por color los símbolos de poste y se conservaron los ubicados a menos de 8 m de la calzada (Figura ⟦ref:fig:postes⟧). En el resto de la zona se conservaron los postes a menos de 12 m del eje de una vía vehicular de OpenStreetMap, umbral calibrado con la clasificación anterior.

## Zona de Cobertura Ampliada

La zona definitiva se trazó como un radio de 1 km alrededor del Nodo PoP (-2.9015°, -78.9814°), recortado al sur por la Circunvalación Sur (E35), pues al otro lado de esta vía el territorio es de ladera con baja densidad habitacional. El polígono resultante (Figura ⟦ref:fig:zona_ampliada⟧) tiene unas **267 ha** y abarca, además de la zona inicial, los sectores de Totoracocha, Monay, Cañaribamba, la Ciudadela La Prensa y el margen sur del río Tomebamba hasta la Av. 24 de Mayo.

<figure id="fig:zona_ampliada" data-latex-placement="htbp">
<img src="Imgs/Zona_Ampliada.jpg" style="width:95.0%" />
<figcaption>Zona de cobertura ampliada (contorno celeste) frente a la zona inicial (contorno amarillo). En rojo, las edificaciones identificadas; la estrella blanca marca el Nodo PoP.</figcaption>
</figure>

<div id="tab:zonas">

| **Indicador** | **Zona inicial** | **Zona ampliada** |
|:---|---:|---:|
| Área (ha) | 49 | 267 |
| Edificaciones identificadas | 620 | 3,221 |
| Viviendas estimadas | 1,463 | 7,592 |
| Edificaciones no residenciales ($`>\SI{1500}{m^2}`$) | 9 | 50 |
| Penetración requerida para 1,000 clientes | 68% | 13% |

Comparación entre la zona inicial y la zona de cobertura ampliada.

</div>

La estimación de viviendas no considera el número de pisos: en edificaciones de dos o tres plantas con departamentos de arriendo, frecuentes en el sector, el número real de hogares será mayor, por lo que la cifra de 7,592 viviendas debe entenderse como un valor conservador.

<figure id="fig:domicilios" data-latex-placement="htbp">
<img src="Imgs/Domicilios_Detalle.jpg" style="width:85.0%" />
<figcaption>Detalle de las edificaciones (polígonos rojos) y de los domicilios estimados (puntos amarillos) en el sector de las calles Pablo Neruda y Constancio Vigil.</figcaption>
</figure>

## Infraestructura de Postería

La capa oficial de CENTROSUR registra **3,065 postes** dentro de la zona de cobertura. Tras la clasificación, **2,672 postes** se ubican en calle y son aptos para el tendido aéreo y la instalación de cajas NAP, lo que equivale a unas 2.8 viviendas por poste. Los 393 restantes, ubicados en parques e interiores de manzana, corresponden mayoritariamente a alumbrado ornamental y se descartaron. La detección automática sobre imágenes sirvió además como validación: 1,854 de los 1,865 postes detectados coinciden con un poste de la capa oficial, con un error posicional mediano de 0.44 m.

<figure id="fig:postes" data-latex-placement="htbp">
<img src="Imgs/Postes_Detectados.png" style="width:85.0%" />
<figcaption>Postes detectados en calle (puntos naranjas) sobre la cartografía de CENTROSUR. Los símbolos negros sin marcar, ubicados en parques e interiores de manzana, fueron descartados. Esta detección se usó para clasificar y validar la capa oficial de postes. El contorno azul corresponde a la zona inicial.</figcaption>
</figure>

La postería identificada permite planificar tendidos aéreos mediante arrendamiento a CENTROSUR y aprovechar la infraestructura cercana a la Subestación 03, previendo además rutas de soterramiento según las exigencias del GAD Municipal.

# Estudio de Mercado y Determinación de la Demanda Potencial

Para dar cumplimiento a los requerimientos de la fase de análisis de mercado y determinar la viabilidad comercial del ISP en la zona de cobertura definida en la sección anterior (radio de 1 km alrededor del Nodo PoP, que abarca sectores como el Barrio La Policía, la Ciudadela El Cisne, Totoracocha, Monay y la Ciudadela La Prensa), se ha estructurado un estudio de demanda fundamentado en fuentes estadísticas secundarias de ARCOTEL, perfiles socioeconómicos locales y tendencias de adopción de banda ancha fija en el Ecuador.

## Universo de Mercado y Población Objetivo

El universo de mercado corresponde a las **7,592 viviendas estimadas** en la zona de cobertura (3,221 edificaciones identificadas), que engloban hogares, unidades familiares y pequeños negocios o PyMEs. La meta comercial del proyecto es alcanzar **unos 1,000 clientes activos**, 960 con la red presupuestada (Sección ⟦ref:sec:nap⟧), equivalentes a una penetración aproximada del 13% de este universo.

- **Crecimiento Habitacional:** De acuerdo con las tasas demográficas del cantón Cuenca, el sector presenta una tasa de crecimiento anual compuesta (CAGR) de nuevos predios residenciales estimada en un $`2.5\%`$ anual.

- **Segmentación de Clientes:** Por el carácter predominantemente residencial del sector, se estima que alrededor del 85% del universo corresponde a hogares (con alta demanda de streaming, educación en línea y redes sociales) y el 15% restante a pequeños negocios locales y tiendas que requieren facturación electrónica y transacciones POS estables. Esta proporción es referencial y deberá validarse mediante un levantamiento de campo en las manzanas seleccionadas para las cajas NAP.

## Análisis de Competencia y Oferta Actual en la Zona

Mediante el levantamiento de información pública y oferta comercial de operadores en Cuenca (tales como ETAPA EP, CNT, Netlife/Megadatos y Fibramax), se identificó que:

- **Brecha de Cobertura y Calidad:** Aunque los grandes operadores poseen infraestructura en las avenidas principales, las manzanas interiores y zonas de expansión periurbana sufren de saturación en redes de cobre antiguas o carecen de una oferta robusta de fibra óptica directa (FTTH) simétrica.

- **Precios del mercado:** los planes de entrada de fibra en Cuenca ya ofrecen entre 350 y 850 Mbps por unos 15 a 16 USD mensuales sin IVA (Tabla ⟦ref:tab:competencia⟧). Además, varios operadores atraen clientes con un precio promocional que sube al terminar la promoción: el plan de entrada de Netlife pasa de 14.75 a 29.50 USD sin IVA. Por lo tanto, planes de 100 a 250 Mbps no serían competitivos, y la oferta del proyecto se diseñó sobre estas referencias (Sección ⟦ref:sec:comercializacion⟧).

<div id="tab:competencia">

| **Operador** |  **Plan** | **Velocidad** | **USD/mes sin IVA** |
|:---|:---|---:|---:|
| ETAPA EP ⟦cite:etapa_planes⟧ |  Starter Flow (oferta vigente desde julio de 2026) | 350 Mbps | 15.99 |
| ETAPA EP ⟦cite:etapa_planes⟧ |  Ideal | 425 Mbps | 25.99 |
| Xtrim ⟦cite:xtrim_planes⟧ |  Plan de entrada | 500 Mbps | 15.00 |
| Xtrim ⟦cite:xtrim_planes⟧ |  Plan con Zapping (TV) | 850 Mbps | 18.00 |
| Netlife ⟦cite:netlife_planes⟧ |  Plan de entrada, precio promocional | 850 Mbps | 14.75 |
| Netlife ⟦cite:netlife_planes⟧ |  Mismo plan, precio regular | 850 Mbps | 29.50 |

Oferta de fibra óptica residencial de operadores con cobertura en Cuenca, según sus sitios web (consultados en diciembre de 2026). Los precios regulares pueden variar y deben confirmarse con los operadores.

</div>

## Metodología de Proyección de Demanda (Horizonte a 5 Años)

Con base en los supuestos de la rúbrica y en tasas de captación habituales para un operador entrante en un mercado urbano con competidores establecidos, se establece una curva de penetración progresiva sobre el universo de 7,592 viviendas (Tabla ⟦ref:tab:demanda⟧):

- **Año 1 (Fase de Lanzamiento):** Penetración estimada del $`3.3\%`$, equivalente a **250 clientes activos**. Esta cifra permite calibrar la red y optimizar el flujo de caja inicial.

- **Año 2:** Penetración del $`7.9\%`$, alcanzando **600 abonados** gracias a campañas de marketing local y portabilidad sin costo de instalación.

- **Año 3 (Meta del Proyecto):** Penetración del $`12.6\%`$, alcanzando **960 clientes activos**, el máximo de la red presupuestada (240 cajas NAP de 4 clientes) y la cifra real de la meta de unos 1,000 (meta que la Sección ⟦ref:sec:rentabilidad⟧ evalúa frente al objetivo SMART de VAN $`>0`$).

- **Años 4 y 5 (Madurez y Expansión):** Estabilización del crecimiento con una penetración objetivo del $`15\%`$ al $`17\%`$ ($`1{,}150`$ a $`1{,}300`$ clientes), valor que supera los 960 puertos de la red y se cubre con la ampliación del año 4 (Sección ⟦ref:sec:nap⟧).

<div id="tab:demanda">

| **Año** | **Clientes** | **Penetración** | **Puertos PON (1:32)** | **Sectores encendidos** | **Splitters 1:4 en NAP** |
|:---|---:|---:|---:|---:|---:|
| 1 | 250 | 3.3% | 8 | 16 | 63 |
| 2 | 600 | 7.9% | 19 | 32 | 150 |
| 3 | 960 | 12.6% | 30 | 32 | 240 |
| 4–5 | 1,150–1,300 | 15–17% | 36–41 | 32$`^{*}`$ | 288–325 |

Proyección de demanda y requerimiento de puertos PON y de splitters 1:4 en las cajas NAP (un splitter por cada 4 clientes) sobre un universo de 7,592 viviendas. La red adoptada prevé 240 cajas NAP (Sección ⟦ref:sec:nap⟧). La columna de puertos indica la capacidad mínima requerida y la de sectores, los sectores construidos según la Sección ⟦ref:sec:fases⟧. $`^{*}`$Sobre 960 clientes se requiere un segundo splitter 1:4 en las cajas llenas y un segundo puerto PON en su sector (Sección ⟦ref:sec:nap⟧).

</div>

## Validación de la Demanda mediante Encuesta

Las penetraciones de la Tabla ⟦ref:tab:demanda⟧ son supuestos de captación. Para validarlas se diseñó una encuesta a hogares y negocios de la zona, que debe aplicarse antes de la decisión de inversión.

**Tamaño de la muestra.** Para una población finita de $`N = 7{,}592`$ viviendas, con un nivel de confianza del 95% ($`z = 1.96`$), un error máximo de 5% ($`e = 0.05`$) y la máxima variabilidad ($`p = q = 0.5`$):
``` math
\begin{equation}
n = \frac{N z^2 p q}{e^2 (N-1) + z^2 p q} = \frac{7{,}592 \times 1.96^2 \times 0.25}{0.05^2 \times 7{,}591 + 1.96^2 \times 0.25} \approx 366 \text{ encuestas}
\end{equation}
```
Con una tasa de no respuesta prevista del 15%, se planifican 430 visitas.

**Muestreo.** El muestreo es estratificado por sector PON, con una cuota proporcional a las viviendas de cada sector, de modo que los resultados se puedan usar para priorizar la construcción. Dentro de cada sector, las viviendas se eligen de forma sistemática sobre la capa de edificaciones del proyecto QGIS (una de cada $`k`$, con un arranque aleatorio), y la ubicación de cada encuesta se registra en una capa nueva.

**Contenido del cuestionario.** El cuestionario tiene 12 preguntas cerradas, que se responden en unos 5 minutos:

- servicio actual: proveedor, tecnología, velocidad contratada y precio mensual;

- satisfacción con el servicio actual y principales problemas (cortes, velocidad, atención);

- intención de cambio: probabilidad de contratar un nuevo proveedor de fibra en los próximos 12 meses;

- disposición a pagar por los planes de la Tabla ⟦ref:tab:planes⟧, con preguntas de precio en escalones;

- perfil del hogar o negocio: número de personas o empleados, dispositivos conectados y usos principales.

**Uso de los resultados.** La intención de cambio, corregida con un factor de conversión del 30 al 50% habitual entre intención y compra, da la penetración esperada de cada sector. La disposición a pagar define la mezcla de planes y el ingreso medio por cliente. Ambos datos alimentan la evaluación financiera de la Sección ⟦ref:sec:rentabilidad⟧, que es muy sensible a ellos.

## Plan de Comercialización y Estrategia de Marketing Mix

El plan de comercialización convierte la curva de demanda de la Tabla ⟦ref:tab:demanda⟧ en metas de venta por periodo y define cómo se alcanzan. Su punto de partida es el análisis de la competencia: el mercado de Cuenca ya ofrece velocidades altas a precios bajos, de modo que el proyecto no puede diferenciarse solo por velocidad.

**Producto.** Internet FTTH simétrico sobre XGS-PON, con ONT Wi-Fi 6 e IPv6 nativo. Los tres planes de la Tabla ⟦ref:tab:planes⟧ cubren el hogar promedio, el hogar con alto consumo (teletrabajo, varias pantallas, videojuegos) y los negocios de la zona.

**Precio.** Se adopta un precio de penetración igual al de entrada del mercado. El plan base cuesta lo mismo que el Starter Flow de ETAPA (15.99 USD) con más velocidad, y el precio queda garantizado durante 24 meses. Esa garantía es la principal diferencia frente a los operadores que suben la tarifa cuando termina la promoción. El plan PyME agrega lo que un negocio valora más que la velocidad: IP pública fija y reparación en 4 horas. Con la mezcla esperada, el ingreso medio por cliente es de unos 19.90 USD mensuales sin IVA, cerca de 240 USD al año, el valor usado en la comparación de estrategias de despliegue (Sección ⟦ref:sec:fases⟧).

<div id="tab:planes">

<table>
<caption>Planes comerciales y precios mensuales en USD (IVA del 15%). La mezcla es un supuesto que se ajustará con los datos de la preventa.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>Plan</strong></th>
<th style="text-align: right;"><strong>Velocidad simétrica</strong></th>
<th style="text-align: right;"><strong>Sin IVA</strong></th>
<th style="text-align: right;"><strong>Con IVA</strong></th>
<th style="text-align: right;"><strong>Mezcla</strong></th>
<th style="text-align: left;"> <strong>Incluye</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Hogar 400</td>
<td style="text-align: right;">400 Mbps</td>
<td style="text-align: right;">15.99</td>
<td style="text-align: right;">18.39</td>
<td style="text-align: right;">65%</td>
<td style="text-align: left;"> ONT Wi-Fi 6, IPv6, precio fijo por 24 meses</td>
</tr>
<tr>
<td style="text-align: left;">Hogar 800</td>
<td style="text-align: right;">800 Mbps</td>
<td style="text-align: right;">21.99</td>
<td style="text-align: right;">25.29</td>
<td style="text-align: right;">25%</td>
<td style="text-align: left;"> Lo anterior y soporte prioritario</td>
</tr>
<tr>
<td style="text-align: left;">PyME 1G</td>
<td style="text-align: right;">1 Gbps</td>
<td style="text-align: right;">39.99</td>
<td style="text-align: right;">45.99</td>
<td style="text-align: right;">10%</td>
<td style="text-align: left;"> IP pública fija, reparación en 4 horas, factura con RUC</td>
</tr>
<tr>
<td colspan="2" style="text-align: left;"><strong>Ingreso medio ponderado</strong></td>
<td style="text-align: right;"><strong>19.89</strong></td>
<td style="text-align: right;"><strong>22.87</strong></td>
<td style="text-align: right;">100%</td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>

</div>

**Plaza (canales de venta).**

- **Venta directa por sector encendido:** la preventa de cada sector empieza cuando su mufa y sus cajas NAP están construidas. Los ejecutivos recorren solo las viviendas asignadas a una caja con puertos libres (capa `Asignacion_``OpcionB` del proyecto de QGIS), de modo que toda venta pueda instalarse en 72 horas.

- **Canales digitales:** TikTok como canal principal de alcance, con videos cortos de instalaciones reales, pruebas de velocidad en vivo y testimonios de vecinos. Es la red social más usada del país, con 15.5 millones de usuarios en febrero de 2025, y concentra a los adultos de 18 a 34 años ⟦cite:tiktok_ecuador⟧. Se complementa con anuncios en Facebook e Instagram segmentados al radio de 1 km del Nodo PoP, atención y contratación por WhatsApp Business, y una página web que verifica la cobertura por dirección. Como TikTok no garantiza una segmentación tan precisa como ese radio, cada video lleva a la página de cobertura para no vender donde no hay red.

- **Alianzas locales:** tiendas y negocios del barrio como puntos de referencia y de pago, y acuerdos con administradores de conjuntos residenciales y edificios.

**Promoción.**

- **Preventa:** instalación gratis y primer mes sin costo para quien firme antes del lanzamiento de su sector.

- **Instalación gratis con permanencia de 12 meses.** Como referencia, Netlife cobra 166.75 USD por la instalación sin promoción ⟦cite:netlife_planes⟧.

- **Programa de referidos:** un mes gratis para el cliente que refiere y para el nuevo cliente.

- **Perifoneo y volantes** en los ejes Max Uhle, Pumapungo, González Suárez y Av. 24 de Mayo durante las semanas de preventa de cada fase.

**Fidelización.** Precio estable, soporte técnico local las 24 horas, aviso proactivo de fallas y mantenimientos por WhatsApp, y una revisión gratuita de la red Wi-Fi del hogar a los 6 meses. La meta es mantener la tasa de bajas por debajo del 1.5% mensual (Sección ⟦ref:sec:operacion⟧).

**Metas de captación.** Para llegar a la base de clientes de cada año hay que reponer también los clientes que se dan de baja. La Tabla ⟦ref:tab:captacion⟧ calcula las altas brutas con una tasa de bajas supuesta del 1.5% mensual sobre la base media del año. En el año 1, las metas trimestrales son de 60 contratos en preventa, 100 clientes al primer trimestre, 160 al segundo, 210 al tercero y 250 al cierre. Con 23 a 42 altas brutas por mes, una pareja de técnicos de instalación alcanza para las altas en los tres años, con hasta unas 2 instalaciones por día hábil (Sección ⟦ref:sec:organigrama⟧).

<div id="tab:captacion">

| **Año** | **Clientes al cierre** | **Altas netas** | **Bajas estimadas** | **Altas brutas** | **Altas por mes** |
|:---|---:|---:|---:|---:|---:|
| 1 | 250 | 250 | 23 | 273 | 23 |
| 2 | 600 | 350 | 77 | 427 | 36 |
| 3 | 960 | 360 | 140 | 500 | 42 |

Metas de captación. Bajas estimadas con una tasa del 1.5% mensual sobre la base media de cada año.

</div>

## Televisión por Internet como Servicio Adicional

La red de fibra puede llevar televisión sin cable coaxial, porque el servicio viaja como tráfico IP y se ve en una aplicación del televisor o del teléfono. Hay dos formas de ofrecerla:

- **IPTV propia:** el ISP opera la plataforma y compra los derechos de los canales. Requiere cabecera o plataforma alquilada, contratos con los programadores y un título habilitante de audio y video por suscripción, distinto del Registro SAI, que debe consultarse con ARCOTEL. Una referencia para 10,000 suscriptores suma unos 28,000 EUR mensuales entre plataforma, distribución y contenido básico ⟦cite:iptv_costos⟧. Con 960 clientes ese gasto se reparte entre muy pocos abonados.

- **Alianza con una plataforma autorizada:** el ISP vende o empaqueta el servicio de un tercero que ya tiene los derechos. Es lo que hace Xtrim con Zapping (Tabla ⟦ref:tab:competencia⟧). No exige equipos nuevos en el Nodo PoP ni decodificador si el cliente tiene un televisor con aplicaciones.

La Tabla ⟦ref:tab:tv⟧ estima el efecto de la alianza sobre el plan ajustado de la Sección ⟦ref:sec:rentabilidad⟧. Se parte del precio público de 5.99 USD mensuales del plan básico de Zapping en 2025 ⟦cite:zapping_precio⟧, 5.21 USD sin IVA, y se supone que el ISP paga el 80% de ese valor (4.17 USD) por suscriptor. El descuento y la adopción son supuestos que deben confirmarse con una cotización.

<div id="tab:tv">

| **Forma de ofrecer la televisión** | **VAN** | **Cambio** | **Equilibrio** |
|:---|---:|---:|---:|
| Sin televisión (plan ajustado) | $`-`$<!-- -->51,370 | – | 22.22 |
| Incluida sin costo para todos los clientes | $`-`$<!-- -->245,794 | $`-`$<!-- -->194,424 | 26.66 |
| Incluida para todos, con 3 USD más en el plan | $`-`$<!-- -->112,382 | $`-`$<!-- -->61,012 | 23.66 |
| **Opcional a 5.21 USD, contratada por el 30%** | **$`-`$<!-- -->41,466** | **+9,904** | **21.99** |

Efecto de la televisión por internet en el VAN del plan ajustado, en USD. El equilibrio es el ingreso medio mensual por cliente que lleva el VAN a cero. Precios sin IVA; se descuenta el 6% de contribuciones y cobranza sobre el ingreso adicional. Cálculo en `Scripts/tv_por_internet.py`.

</div>

Regalar la televisión no es viable: con 960 clientes costaría unos 4,000 USD cada mes. Se recomienda ofrecerla como **adicional opcional**, mediante alianza, a partir del segundo año. Su aporte directo es pequeño, unos 0.73 USD por suscriptor al mes, y su valor principal es comercial, porque iguala la oferta de la competencia y ayuda a retener clientes. No se incluye en el caso base hasta tener una cotización y la respuesta de ARCOTEL.

En la red no hace falta ampliar equipos. Una transmisión en alta definición ocupa unos 5 Mbps. Si el 30% de los clientes ve televisión a la vez, el tráfico medio en la hora pico sube de 3.4 a unos 4.9 Mbps por cliente, por debajo de los 10 Mbps con los que se dimensiona el enlace (Tabla ⟦ref:tab:wan⟧).

# Dimensionamiento de Tráfico y Análisis de Capacidad (Red XGS-PON)

Para garantizar el rendimiento óptimo del ISP en su fase de lanzamiento y su escalabilidad hacia la meta del año 3 (unos 1,000 clientes activos, 960 en la red presupuestada, equivalentes a una penetración del 13% sobre las 7,592 viviendas estimadas de la zona), se ha desarrollado un modelo de dimensionamiento basado en perfiles de tráfico residencial y comercial, aplicando los principios de la tecnología XGS-PON y arquitectura de red óptica pasiva (ODN).

## Fase de Arranque y Demanda Comercial

Como estrategia financiera y operativa ante la curva de adopción del mercado, el proyecto dimensiona su infraestructura inicial para **250 clientes activos en el primer año**, lo que representa un 3.3% de las viviendas de la zona de cobertura. Por capacidad bastarían 8 puertos PON, pero como cada puerto atiende un sector geográfico fijo, el lanzamiento enciende 16 de los 32 sectores (3,817 viviendas), de modo que la meta del año 1 equivale a una penetración del 6.6% en la zona servida. Los 16 sectores restantes se construyen durante el primer año de operación y entran en servicio antes del año 2 (Sección ⟦ref:sec:fases⟧). Este arranque permite validar la estabilidad de la planta externa, calibrar los procesos de instalación y optimizar el flujo de caja operativo (OPEX) inicial, escalando hasta los 32 puertos, uno por sector, con los que la red atiende a 960 clientes (Tabla ⟦ref:tab:demanda⟧).

## Perfiles de Velocidad y Planes Comerciales

Los perfiles comerciales se definieron en el plan de comercialización (Tabla ⟦ref:tab:planes⟧) a partir de la oferta de la competencia: Hogar 400 (400 Mbps simétricos) para el consumo masivo de streaming, navegación y redes sociales; Hogar 800 (800 Mbps) para hogares con muchos dispositivos, teletrabajo y videojuegos en la nube; y PyME 1G (1 Gbps) para negocios que requieren baja latencia, IP fija y transacciones electrónicas estables. Los tres caben en la capacidad de 10 Gbps simétricos del puerto XGS-PON.

## Estrategia de Sobresuscripción (Oversubscription) y Ancho de Banda Mayorista

Para evitar la ineficiencia financiera de contratar un enlace de internet dedicado equivalente a la suma aritmética de las velocidades máximas de los abonados, se aplica una tasa de sobresuscripción (contención). Estadísticamente, los usuarios no utilizan el 100% de su ancho de banda contratado de manera simultánea.

- **Demanda nominal:** con la mezcla de planes de la Tabla ⟦ref:tab:planes⟧ (65% de 400 Mbps, 25% de 800 Mbps y 10% de 1 Gbps), la velocidad contratada promedio es de 560 Mbps por cliente, y la demanda nominal es $`D = N \times \SI{560}{Mbps}`$, donde $`N`$ es el número de clientes activos.

- **Criterio de dimensionamiento:** el enlace no se calcula sobre la velocidad contratada, sino sobre el tráfico real por cliente en la hora pico. Las mediciones de OpenVault en el primer trimestre de 2025 dan un consumo medio de 1.544 GB por suscriptor en la hora pico, unos 3.4 Mbps sostenidos ⟦cite:openvault⟧. El enlace se dimensiona para ofrecer al menos 10 Mbps por cliente en la hora pico, unas tres veces ese promedio, lo que deja margen para el crecimiento del consumo y para picos de simultaneidad. Con 250 clientes, la holgura es mayor (20 Mbps por cliente), porque una base pequeña tiene menos multiplexación estadística. La contención equivalente sobre la velocidad nominal pasa de 1:28 a 1:54 (Tabla ⟦ref:tab:wan⟧). El enlace se amplía cuando su utilización en la hora pico supera el 70% (Sección ⟦ref:sec:operacion⟧).

<div id="tab:wan">

| **Año** | **Clientes** | **Demanda nominal** | **Enlace WAN** | **Por cliente en hora pico** | **Contención nominal** |
|:---|---:|---:|---:|---:|:--:|
| 1 | 250 | 140 Gbps | 5 Gbps | 20 Mbps | 1:28 |
| 2 | 600 | 336 Gbps | 7.5 Gbps | 12.5 Mbps | 1:45 |
| 3 | 960 | 538 Gbps | 10 Gbps | 10.4 Mbps | 1:54 |

Dimensionamiento del enlace de tránsito IP mayorista según la curva de demanda.

</div>

En la red de acceso tampoco hay riesgo de saturación. La demanda nominal de un puerto lleno ($`32 \times \SI{560}{Mbps} \approx \SI{17.9}{Gbps}`$) supera los 10 Gbps del puerto, pero su tráfico en la hora pico es de unos $`32 \times \SI{3.4}{Mbps} \approx \SI{0.11}{Gbps}`$. Aun con los 10 Mbps por cliente del enlace WAN, son 0.32 Gbps, el 3% de la capacidad del puerto. Un puerto puede entregar la velocidad completa a 12 clientes de 800 Mbps al mismo tiempo.

## Arquitectura de la Red Óptica Pasiva (ODN) y Topología de Splitters

Para interconectar la OLT (ubicada en el cuarto de equipos principal) con los predios de la zona de cobertura, se ha adoptado una **arquitectura de doble nivel de división óptica (Splitters)** con una relación total de distribución de **1:32 por puerto PON**, cumpliendo con los estándares de la UIT para redes de alta velocidad:

1.  **Primer Nivel (Splitter 1:8 en mufa de sector):** Ubicado en una mufa de empalme sobre la postería, en el centro de cada sector PON. Deriva la fibra que llega desde la OLT hacia las cajas NAP del sector, que son entre 6 y 8.

2.  **Segundo Nivel (Splitter 1:4 en caja NAP):** Ubicado en las cajas herméticas de distribución aérea, instaladas en postes de CENTROSUR. Cada salida alimenta a un abonado mediante una acometida de fibra individual (*drop cable*).

<figure id="fig:splitters" data-latex-placement="htbp">
<p><img src="Imgs/Esquema_Division_Optica.png" style="width:95.0%" alt="image" /></p>
<figcaption>División óptica de un puerto PON en dos niveles y cantidades totales de la red.</figcaption>
</figure>

La Figura ⟦ref:fig:splitters⟧ muestra la división completa de un puerto. Esta estructura de doble nivel (1:8 $`\times`$ 1:4 = 1:32) mantiene la relación de 32 abonados por puerto PON y las mismas pérdidas de inserción que la combinación 1:4 $`\times`$ 1:8, pero acerca la caja NAP a cada vivienda. Además, aísla las fallas físicas por sector y mantiene la potencia recibida en las ONTs dentro de los márgenes de sensibilidad del transceptor (clase N1 o N2).

Para la meta de unos 1,000 clientes se construyen 32 puertos PON, 32 splitters primarios 1:8 y 240 cajas NAP. Como cada caja lleva un splitter 1:4, la capacidad real de la red es de $`240 \times 4 = 960`$ clientes, y esa es la cifra que usan el presupuesto y el análisis de rentabilidad. El diseño detallado de la ubicación de las cajas se presenta en la Sección ⟦ref:sec:nap⟧.

## Ubicación de las Cajas NAP

Las cajas NAP se ubicaron sobre la capa de domicilios y la postería oficial de CENTROSUR (Sección ⟦ref:sec:zona⟧), con los siguientes criterios:

- **Postes candidatos:** solo postes en calle con red de baja tensión. Se excluyeron los 278 postes con transformador de distribución, identificados con las capas de transformadores y de tramos de baja tensión del geoportal de CENTROSUR ⟦cite:centrosur_geo⟧, porque la distribuidora restringe la carga adicional sobre ellos. Quedaron **2,208 postes aptos**.

- **Longitud de acometida:** se fijó como criterio de diseño un máximo de 150 m. La norma de ARCOTEL no establece una longitud máxima, pero exige que la acometida vaya adosada a la red de distribución hasta el poste más cercano al predio ⟦cite:arcotel_aereas⟧. Por esa razón la distancia se midió siguiendo la red vial de OpenStreetMap ⟦cite:osm⟧ desde la caja hasta el poste más cercano a la vivienda, más el tramo final hasta la fachada. No se usó la distancia en línea recta.

- **Optimización:** se resolvió un problema de *p*-medianas con capacidad. Cada caja atiende como máximo un 15% más que el promedio de viviendas, y se minimiza la longitud total de las acometidas, con una penalización para las que superan 150 m. La asignación de viviendas a cajas se obtuvo como un flujo de costo mínimo, y la ubicación de cada caja se refinó de forma iterativa entre los postes aptos.

- **Sectorización:** las cajas se agruparon por proximidad en 32 sectores, uno por puerto PON, y se codificaron como `PONxx-Nyy`.

Se evaluaron dos alternativas con la misma OLT y la misma relación 1:32 (Tabla ⟦ref:tab:opciones_nap⟧).

<div id="tab:opciones_nap">

| **Indicador** | **Opción A (descartada)** | **Opción B (adoptada)** |
|:---|---:|---:|
| Cajas NAP | 128 | 240 |
| Splitters (primario $`\times`$ NAP) | 1:4 $`\times`$ 1:8 | 1:8 $`\times`$ 1:4 |
| Cajas NAP por puerto PON | 4 | 6–8 |
| Viviendas por caja (mín / prom / máx) | 18 / 59 / 71 | 7 / 32 / 37 |
| Acometida mediana | 100 m | 71 m |
| Acometida del percentil 90 | 150 m | 120 m |
| Acometida máxima | 419 m | 228 m |
| Viviendas a más de 150 m | 764 (10.1%) | 65 (0.9%) |
| Cajas con alguna vivienda a más de 150 m | 89 | 30 |

Comparación de las alternativas de ubicación de cajas NAP sobre 7,592 viviendas.

</div>

**Opción A (descartada):** 128 cajas NAP con splitter 1:8, unas 59 viviendas por caja. Usa menos cajas, pero cada una debe cubrir unos 21 postes, de modo que el 10% de las viviendas queda a más de 150 m de su caja y la acometida mediana llega a 100 m (Figura ⟦ref:fig:nap_a⟧). Esto encarece la instalación y aumenta el número de acometidas largas que recorren varios vanos, contrario al criterio de menor impacto visual de la norma de ARCOTEL. Se mantiene documentada en el proyecto de QGIS como alternativa de referencia.

<figure id="fig:nap_b" data-latex-placement="p">
<img src="Imgs/NAP_OpcionA_Zona.png" style="width:74.0%" />
<img src="Imgs/NAP_OpcionB_Zona.png" style="width:74.0%" />
<figcaption>Opción B (adoptada): 240 cajas NAP codificadas <code>PONxx-Nyy</code>. Cada color corresponde a un sector PON de 6 a 8 cajas.</figcaption>
</figure>

**Opción B (adoptada):** 240 cajas NAP con splitter 1:4, unas 32 viviendas por caja (Figura ⟦ref:fig:nap_b⟧). El 78% de las viviendas queda a menos de 100 m de su caja y solo 65 viviendas (0.9%) superan 150 m, ubicadas en manzanas del borde de la zona con poca postería. Los 32 sectores PON agrupan entre 162 y 296 viviendas (237 en promedio): 20 sectores con 8 cajas, 8 con 7 y 4 con 6. Con 960 clientes (12.6% de las viviendas), cada caja atiende a 4 clientes, la capacidad de su splitter 1:4.

El despliegue es progresivo: los sectores se construyen en dos fases (Sección ⟦ref:sec:fases⟧) y el splitter 1:4 de cada caja NAP se instala con su primer cliente. Las 16 salidas libres de los splitters primarios (en los sectores de 6 y 7 cajas) se reservan para instalar un segundo splitter 1:4 en las cajas que se llenen antes que el resto; no se cuentan en los 960 clientes ni en el presupuesto. Para superar los 960 clientes no hace falta tender cable. Las cajas presupuestadas son de 8 puertos y admiten un segundo splitter 1:4, la troncal lleva 2 hilos por sector y ninguna rama de distribución alimenta a más de 6 cajas con su cable de 12 hilos. Con un segundo puerto PON y un segundo splitter 1:8 por sector, la red puede llegar a 1,920 clientes. El costo de esa ampliación (OLT, módulos, splitters, fusiones y certificación) está en la hoja `Ampliacion` del libro de rentabilidad y se paga con las inversiones de los años 4 y 6, fuera del presupuesto de construcción.

## Estrategia de Despliegue por Fases

Como cada puerto PON atiende un sector geográfico fijo de unas 237 viviendas, la cobertura comercial depende del número de sectores construidos y conectados a la OLT, no solo del número de clientes. Se compararon tres estrategias para el año 1 (Tabla ⟦ref:tab:fases⟧). Las cantidades provienen del trazado poste a poste de la red troncal y de distribución (Sección ⟦ref:sec:ruteo⟧), contabilizando para cada escenario los vanos que sirven a los sectores encendidos. Los costos incluyen solo los rubros que cambian entre estrategias (planta externa y puertos de la OLT); el chasis de la OLT, las ONT, las acometidas y los splitters 1:4 dependen del número de clientes y son iguales en los tres casos.

<div id="tab:fases">

| **Sectores encendidos en el año 1** | **8** | **16 (adoptada)** | **32** |
|:---|---:|---:|---:|
| Viviendas cubiertas | 1,918 | 3,817 | 7,592 |
| Cajas NAP | 59 | 118 | 240 |
| Cable de distribución | 7.1 km | 14.4 km | 29.1 km |
| Cable troncal | 2.1 km | 5.0 km | 10.8 km |
| Postes ocupados | 270 | 559 | 1,126 |
| Planta externa (USD, sin IVA) | 41,696 | 84,082 | 168,477 |
| OLT y módulos XGS-PON (USD, sin IVA) | 6,091 | 8,743 | 17,485 |
| **Inversión inicial diferencial (USD)** | **47,787** | **92,824** | **185,962** |
| Penetración necesaria para 250 clientes | 13.0% | 6.6% | 3.3% |

Comparación de estrategias de despliegue en el año 1. Costos calculados con los precios unitarios de la Sección ⟦ref:sec:presupuesto⟧ y con las cantidades de los sectores encendidos en cada caso. El router de borde, el servidor de gestión y la adecuación del Nodo PoP son iguales en las tres estrategias y no se incluyen.

</div>

- **8 sectores:** es la opción de menor inversión inicial, unos 138,000 USD menos que el despliegue total, y reduce el arriendo a unos 270 postes. Sin embargo, alcanzar 250 clientes exigiría una penetración del 13% en el primer año, que es la meta del año 3. Con una penetración realista de 3 a 5% se obtendrían entre 60 y 100 clientes. A unos 240 USD anuales por cliente, los ingresos no percibidos están entre 36,000 y 46,000 USD, más que el ahorro financiero de diferir la inversión (14,000 a 28,000 USD). Además, construir en varias etapas encarece la obra diferida en un 5 a 10% por movilizaciones adicionales.

- **32 sectores:** cubre toda la zona desde el inicio, pero obliga a invertir unos 186,000 USD y a pagar el arriendo de unos 1,126 postes desde el primer mes, con una penetración del 3.3% que deja muchas cajas NAP sin clientes durante el primer año.

- **16 sectores (adoptada):** los sectores PON01 a PON16, los más cercanos al Nodo PoP, se construyen antes del lanzamiento, y los sectores PON17 a PON32, durante el primer año de operación. La inversión inicial es la mitad que la del despliegue total, la meta de 250 clientes requiere una penetración alcanzable del 6.6%, y la inversión diferida (unos 93,000 USD) se ejecuta con ingresos ya en operación. Con esta secuencia los 32 sectores están construidos antes de que la demanda del año 2 requiera 19 puertos PON.

La Figura ⟦ref:fig:fases⟧ resume la secuencia.

<figure id="fig:fases" data-latex-placement="htbp">
<p><img src="Imgs/Esquema_Fases.png" style="width:95.0%" alt="image" /></p>
<figcaption>Secuencia de despliegue de los sectores y de ampliación de la capacidad.</figcaption>
</figure>

El arrendamiento de postes se calcula con la tarifa máxima regulada por ARCOTEL, 8.83 USD por poste al año ⟦cite:arcotel_postes⟧; el valor final lo fija el contrato con CENTROSUR. Con 1,126 postes ocupados, el costo es de unos 9,900 USD al año. El diseño presentado en el proyecto de QGIS corresponde al despliegue completo de los 32 sectores, con el campo `fase` (1 o 2) en cada caja NAP para identificar su etapa de construcción.

# Investigación Normativa y Permisos

Para garantizar la viabilidad y legalidad en la operación del ISP, es indispensable cumplir con los marcos regulatorios nacionales y locales, empezando por la Ley Orgánica de Telecomunicaciones y su reforma de 2025 ⟦cite:ley_telecomunicaciones⟧. A continuación, se detalla la hoja de ruta de los requerimientos normativos exigidos para el despliegue de infraestructura y prestación del servicio.

## Constitución de la Compañía y Obtención del RUC

Como paso previo a cualquier trámite de habilitación, se conformará legalmente la empresa bajo la Ley de Compañías, estableciendo un objeto social específico para la provisión de servicios de telecomunicaciones. Una vez inscrita, se gestionará el Registro Único de Contribuyentes (RUC) ante el Servicio de Rentas Internas (SRI), requisito fundamental para operar comercialmente e iniciar los procesos ante ARCOTEL.

## Matriz de Trámites con Plazos y Costos

El proyecto debe gestionar permisos ante tres entidades principales. La matriz a continuación sintetiza las obligaciones, tiempos y consideraciones de costos para la habilitación de la red:

|  **Entidad** | Descripción del Trámite o Permiso | Plazo Estimado | Consideración de Costo |
|:---|:---|:---|:---|
| **ARCOTEL** | Obtención del Registro de Servicio de Acceso a Internet (SAI), con vigencia de 15 años. Involucra la presentación de proyecto técnico, legal y de dimensionamiento. | 45 - 60 días | Pago de derechos de concesión (semestrales) y contribución del 1% de los ingresos facturados. |
| **GAD Cuenca** | Permisos de ocupación del espacio público, intervención en calzadas o aceras, y apertura de zanjas. | 30 - 45 días | Tasas municipales por uso de suelo; previsión ante futura ordenanza de soterramiento. |
| **CENTROSUR** | Contrato de arrendamiento de infraestructura y postería eléctrica para el despliegue de cableado aéreo. | 20 - 30 días | Tarifa máxima regulada de 8.83 USD por poste al año ⟦cite:arcotel_postes⟧, en el marco del Acuerdo Ministerial 017-2017; el valor final lo fija el contrato. |

Matriz de trámites y permisos para el despliegue del ISP.

## Normativa Técnica para el Tendido Aéreo

El diseño de la red de distribución y de las acometidas se rige por tres fuentes: la norma de ARCOTEL, las condiciones de la distribuidora eléctrica propietaria de los postes y la regulación municipal.

**ARCOTEL.** La Resolución ARCOTEL-2026-0086, *Norma técnica para el despliegue, ordenamiento y mantenimiento de redes físicas aéreas* ⟦cite:arcotel_aereas⟧, deroga las resoluciones 2017-0584 y 2018-0196 y fija los requisitos aplicables al proyecto:

- Altura mínima del cable más bajo: 5 m sobre la acera y 6 m en cruces de calle, y al menos 50 cm por debajo de la red de baja tensión.

- Vano máximo de 50 m entre postes en zona urbana.

- En redes nuevas, máximo 2 cables de transporte o distribución y 8 de acceso por poste.

- Reserva aérea de cable de hasta el 40% del vano, en figura de “8”, a 1 m del poste.

- Prohibición de usar postes ornamentales, de solo alumbrado público o estructuras de subtransmisión, salvo autorización del propietario.

- Se evitan los cruces aéreos de calle; cuando son inevitables, se realizan en el poste más próximo a la esquina.

- Etiqueta de identificación resistente a la intemperie en cables, elementos activos y pasivos (incluidas las cajas NAP) y en cada acometida.

- Las acometidas van adosadas a los paquetes de cables de distribución hasta el poste más cercano al predio e ingresan por un solo punto. La altura mínima de ingreso es de 3 m si el predio está en la misma acera del poste y de 6 m si está en la acera opuesta. Las acometidas nuevas siguen la NEC-SB-TE.

- El operador retira a su costo las acometidas y los cables en desuso.

La norma no fija una longitud máxima de acometida. El límite de 150 m adoptado en la Sección ⟦ref:sec:nap⟧ es un criterio de diseño propio.

**CENTROSUR.** Como propietaria de la postería, autoriza la ocupación mediante contrato de arrendamiento, cobra el arriendo y fija sus propias restricciones técnicas. Rige la condición más exigente entre la norma del operador, la de ARCOTEL y la del dueño del poste. Por ello no se ubicaron cajas NAP en postes con transformador de distribución.

**GAD Municipal de Cuenca.** A la fecha no existe una ordenanza aprobada sobre cableado aéreo. En julio de 2026 CENTROSUR presentó al Concejo Cantonal una propuesta que crea un registro municipal de redes y soportes en el espacio público, obliga a retirar los cables obsoletos a costo del operador y plantea la transición a red subterránea donde exista factibilidad técnica ⟦cite:mercurio_ordenanza⟧. Paralelamente, CENTROSUR ejecuta el programa “Adiós tallarines” de retiro de cables en desuso. A nivel nacional rige el Plan Nacional de Soterramiento y Ordenamiento ⟦cite:mintel_soterramiento⟧. Además, desde 2026 ARCOTEL no permite el tendido aéreo donde existan ductos subterráneos disponibles, por lo que antes de la construcción debe verificarse la canalización existente en la zona.

## Contrato de Adhesión y Políticas de Protección de Datos

En estricto cumplimiento con la normativa técnica de ARCOTEL, se elaborará un modelo de contrato de adhesión que regule la relación con los abonados. Adicionalmente, alineado a la *Ley Orgánica de Protección de Datos Personales (2021)* ⟦cite:ley_datos⟧, el contrato integrará cláusulas que aseguren la confidencialidad, el consentimiento informado, y el adecuado tratamiento de la información personal de los 1000 clientes proyectados.

## Registro Ambiental en el SUIA

De acuerdo con el Código Orgánico del Ambiente y su reglamento ⟦cite:codigo_ambiente⟧, el proyecto deberá regularizarse mediante un Registro Ambiental a través del Sistema Único de Información Ambiental (SUIA). Se formulará un Plan de Manejo Ambiental centrado en mitigar el impacto de las obras civiles y la gestión adecuada de residuos, tales como chatarra electrónica, sobrantes de fibra óptica y herrajes.

**Identificación y valoración de impactos.** La Tabla ⟦ref:tab:matriz_ambiental⟧ cruza las actividades del proyecto con los factores ambientales y sociales que pueden afectar, en una matriz de Leopold simplificada. Cada celda indica el signo del impacto y su magnitud e importancia, en una escala de 1 a 5.

<div id="tab:matriz_ambiental">

| **Actividad** | **Aire y ruido** | **Suelo** | **Paisaje** | **Arbolado** | **Tránsito y seguridad** | **Residuos** | **Socioeconómico** |
|:---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| Transporte y acopio de materiales | $`-`$<!-- -->2/2 |  |  |  | $`-`$<!-- -->2/2 |  | +1/2 |
| Plantado de 7 postes | $`-`$<!-- -->2/2 | $`-`$<!-- -->2/2 | $`-`$<!-- -->1/2 |  | $`-`$<!-- -->2/3 | $`-`$<!-- -->1/2 | +1/1 |
| Tendido de 39.8 km de cable | $`-`$<!-- -->1/2 |  | $`-`$<!-- -->2/3 | $`-`$<!-- -->2/3 | $`-`$<!-- -->3/3 | $`-`$<!-- -->1/2 | +2/2 |
| Mufas, cajas NAP y fusiones |  |  | $`-`$<!-- -->1/2 |  | $`-`$<!-- -->1/2 | $`-`$<!-- -->2/2 | +1/1 |
| Cruces por puentes | $`-`$<!-- -->1/1 |  | $`-`$<!-- -->2/3 |  | $`-`$<!-- -->2/3 | $`-`$<!-- -->1/1 |  |
| Acometidas a clientes |  |  | $`-`$<!-- -->1/2 | $`-`$<!-- -->1/1 | $`-`$<!-- -->1/2 | $`-`$<!-- -->1/2 | +2/3 |
| Operación del nodo y de la red | $`-`$<!-- -->1/1 |  |  |  |  | $`-`$<!-- -->2/3 | +3/4 |

Matriz de identificación y valoración de impactos (signo, magnitud/importancia, escala de 1 a 5). Las celdas vacías no tienen interacción significativa.

</div>

Los impactos negativos son bajos, puntuales y temporales, porque la red es aérea, usa postes existentes y solo requiere 7 postes nuevos. Los de mayor importancia son tres:

- el riesgo en el tránsito y para los peatones durante el tendido;

- el impacto visual del cable sobre la postería, en particular en los puentes;

- los residuos electrónicos de la operación: ONT retiradas, baterías del UPS y equipos dados de baja.

El servicio de internet y el empleo local son los impactos positivos de mayor importancia. La Tabla ⟦ref:tab:pma⟧ resume las medidas del Plan de Manejo Ambiental.

<div id="tab:pma">

| **Impacto** |  **Medida** |  **Responsable** |  **Indicador** |
|:---|:---|:---|:---|
| Riesgo en el tránsito y para peatones |  Señalización con conos y cintas, permiso de ocupación de vía, trabajo en horario diurno y fuera de horas pico |  Contratista y supervisor de obra |  Incidentes en obra = 0 |
| Ruido y emisiones |  Vehículos con revisión técnica vigente, sin trabajos nocturnos y apagado de motores en espera |  Contratista |  Quejas de vecinos registradas |
| Afectación al arbolado |  Poda mínima solo con autorización municipal; desvío del cable antes que la poda |  Contratista y Jefe Técnico |  Podas autorizadas / podas ejecutadas = 100% |
| Impacto visual |  Reservas en raquetas, cable tensado sin flechas excesivas, retiro de cables en desuso y etiquetado según la norma de CENTROSUR |  Contratista |  Postes con observaciones en la inspección de CENTROSUR |
| Residuos de obra |  Recolección diaria de sobrantes de cable, retazos de fibra y embalajes; entrega de chatarra metálica a reciclaje |  Contratista |  Kg de residuos entregados a gestores |
| Residuos electrónicos |  Recuperación de ONT en las bajas (comodato), entrega de equipos y baterías dados de baja a un gestor ambiental autorizado |  Jefe Técnico |  Manifiestos de entrega al gestor |

Medidas del Plan de Manejo Ambiental.

</div>

# Ingeniería y Diseño Técnico de la Red

La fase de ingeniería y diseño técnico constituye el núcleo de la infraestructura del ISP FTTH, estableciendo la convergencia entre la arquitectura lógica de red (direccionamiento, protocolos y control de tráfico) y la arquitectura física de la Red Óptica de Distribución (ODN). El diseño se ha estructurado para garantizar alta disponibilidad, escalabilidad y estricto cumplimiento con las normativas técnicas nacionales.

## Red Lógica: Esquema de Enrutamiento y Direccionamiento IP

Para garantizar una gestión ordenada, segura y escalable del tráfico de los abonados en la zona de cobertura, la red lógica se ha segmentado bajo los siguientes criterios de ingeniería:

- **Estrategia de Salida a Internet y ASN:** En su fase de lanzamiento (arranque con 250 clientes), el ISP operará bajo un modelo de Tránsito IP Mayorista con asignación de subredes públicas y gestión de traducción de direcciones mediante **CGNAT (Carrier-Grade NAT)** en el enrutador de borde. No obstante, la arquitectura de enrutamiento se diseña bajo un perfil *BGP-Ready*, permitiendo que la empresa solicite su propio **Sistema Autónomo (ASN)** y bloques independientes ante LACNIC al alcanzar la madurez operativa del proyecto (Año 3).

- **Implementación Dual-Stack (IPv4 e IPv6):** En estricto cumplimiento con las directrices de transición tecnológica exigidas por ARCOTEL ante el agotamiento de direcciones IPv4, la red implementará una arquitectura *Dual-Stack*. Se utilizarán bloques de IPv4 privados para los abonados enmascarados tras CGNAT, combinados con una asignación nativa de prefijos IPv6 (bloques /48 para la red de distribución y /64 o /56 por cliente final vía SLAAC/DHCPv6).

- **Protocolo de Enrutamiento Interno (IGP):** Se implementará el protocolo **OSPF (Open Shortest Path First)** en el núcleo de red para asegurar la convergencia dinámica y el balanceo de tráfico entre la OLT XGS-PON y el enrutador de borde, garantizando rutas redundantes ante posibles fallos de enlaces.

- **Segmentación por VLANs:** El tráfico se aislará lógicamente mediante VLANs específicas:

  - *VLAN 10:* Gestión y administración de equipos activos (OLT, ONTs, switches).

  - *VLAN 20:* Tráfico de datos de abonados residenciales (Internet de banda ancha).

  - *VLAN 30:* Tráfico corporativo / PyME (con QOS priorizado).

La Figura ⟦ref:fig:topologia⟧ reúne estos elementos en el recorrido del tráfico, desde el proveedor de tránsito hasta el cliente.

<figure id="fig:topologia" data-latex-placement="htbp">
<p><img src="Imgs/Esquema_Topologia.png" style="width:98.0%" alt="image" /></p>
<figcaption>Topología lógica de la red. El segundo proveedor de tránsito es una mejora prevista, no incluida en el presupuesto.</figcaption>
</figure>

**Gestión del tráfico y evaluación de MPLS.** Se evaluó usar MPLS para priorizar y separar el tráfico. El router de borde previsto lo admite por software (LDP y VPLS en RouterOS ⟦cite:mikrotik_mpls⟧), pero no se adopta en el lanzamiento, porque MPLS conmuta etiquetas entre varios enrutadores y esta red tiene un solo Nodo PoP con un solo enrutador. No habría caminos alternativos que elegir, y sí más configuración, una MTU mayor en los enlaces y personal con esa formación. Con la red prevista, el mismo objetivo se cumple con herramientas más simples:

- las VLAN 10, 20 y 30 separan la gestión, los hogares y las PyME;

- la prioridad 802.1p y DSCP atiende primero la gestión y la VLAN 30 cuando el enlace WAN se congestiona;

- la asignación dinámica de ancho de banda (DBA) de la OLT garantiza una subida mínima a cada ONT;

- el límite de velocidad por plan se aplica desde el servidor RADIUS.

MPLS se incorporará cuando exista un segundo Nodo PoP o un anillo entre nodos, o cuando se vendan enlaces privados entre sucursales (L2VPN o L3VPN) a empresas. Antes de activarlo hay que probar en laboratorio el rendimiento del router, porque el tráfico con MPLS puede perder la aceleración por hardware.

## Red Física y Arquitectura de la ODN (Optical Distribution Network)

La infraestructura pasiva de fibra óptica se ha diseñado bajo una topología de red óptica pasiva simétrica de 10 Gbps (**XGS-PON**), interconectando el cuarto de equipos principal (Nodo PoP) con la zona de cobertura de 267 ha mediante una red aérea apoyada en la postería de CENTROSUR.

- **Medios de Transmisión y Cableado Troncal:** Desde la OLT principal, se despliega una red troncal en árbol de cables de fibra óptica autosoportados **ADSS de 96, 48, 24 y 12 hilos**, dimensionados con 2 hilos por sector aguas abajo, y una red de distribución con cables ADSS de 12 hilos (Sección ⟦ref:sec:ruteo⟧), garantizando inmunidad electromagnética frente al tendido eléctrico de media y baja tensión compartido.

- **Topología de División Óptica (Splitters en Doble Nivel):** Se implementa una relación de división total de **1:32 por puerto PON**, estructurada en dos niveles para optimizar el uso de fibra y facilitar el mantenimiento correctivo zonal:

  1.  *Primer Nivel (Splitter 1:8):* Ubicado en la mufa de cada uno de los 32 sectores PON.

  2.  *Segundo Nivel (Splitter 1:4):* Ubicado en las 240 cajas NAP (Network Access Point) instaladas en la postería de distribución frente a los predios (Sección ⟦ref:sec:nap⟧).

- **Presupuesto de Potencia Óptica (Link Loss Budget):** El diseño de la ODN contempla los límites de atenuación permitidos por los transceptores de clase N1 (presupuesto máximo de 29 dB). Según el trazado de la Sección ⟦ref:sec:ruteo⟧, el caso más desfavorable es la caja PON27-N2, con un recorrido de 2.05 km entre la OLT y la ONT (troncal, distribución con 5% de reserva y acometida) y 11 empalmes. Considerando la atenuación de la fibra ($`\approx \SI{0.35}{dB/km}`$), las pérdidas típicas de los splitters de doble nivel (10.5 dB para 1:8 y 7.2 dB para 1:4), cuatro conectores de 0.5 dB, once empalmes de 0.1 dB y un margen de reserva de 3 dB:
  ``` math
  \begin{equation}
          L_{\text{total}} = 2.05(0.35) + 10.5 + 7.2 + 4(0.5) + 11(0.1) + 3 = \SI{24.5}{dB} < \SI{29}{dB}
  \end{equation}
  ```
  La holgura de 4.5 dB asegura que la potencia recibida en las ONTs se mantenga dentro del rango de sensibilidad de recepción (entre −8 dBm y −27 dBm), garantizando una transmisión libre de errores incluso en los domicilios más alejados del Nodo PoP.

La Figura ⟦ref:fig:presupuesto_optico⟧ muestra cuánto aporta cada elemento. Los dos splitters suman 17.7 dB, el 72% de la pérdida del peor enlace, mientras que la fibra aporta menos de 1 dB: el límite de la red lo fija la división y no la distancia.

<figure id="fig:presupuesto_optico" data-latex-placement="htbp">
<p><img src="Imgs/Esquema_Presupuesto_Optico.png" style="width:98.0%" alt="image" /></p>
<figcaption>Presupuesto óptico del peor enlace (caja PON27-N2) frente al límite de la clase N1.</figcaption>
</figure>

## Selección y Justificación de Componentes

**Tecnología de acceso.** Se compararon cuatro tecnologías para atender a 1,000 clientes con velocidades de 400 a 1000 Mbps (Tabla ⟦ref:tab:tecnologias⟧). Se eligió XGS-PON por tres razones:

- Es la única opción que ofrece 1 Gbps simétrico con una red pasiva, sin equipos energizados en la calle.

- Comparte la misma planta de fibra que GPON. El costo adicional está solo en la OLT y en las ONT.

- Iguala la oferta de 850 Mbps de la competencia con holgura y permite crecer sin rehacer la planta externa.

<div id="tab:tecnologias">

| **Tecnología** |  **Capacidad por puerto o celda** |  **Ventajas** |  **Desventajas para este proyecto** |
|:---|:---|:---|:---|
| GPON |  2.5 Gbps de bajada y 1.25 Gbps de subida, compartidos por 32 a 64 clientes |  Equipos más baratos y muy difundidos |  No permite ofrecer 1 Gbps simétrico; queda corto frente a los planes de 850 Mbps de la competencia |
| **XGS-PON (adoptada)** |  10 Gbps simétricos, compartidos por 32 clientes |  Simétrica, red pasiva, misma fibra que GPON, convive con GPON en la misma ODN |  OLT y ONT más caras que en GPON |
| HFC (DOCSIS 3.1) |  Varios Gbps de bajada, subida limitada, compartidos por nodo |  Reusa redes de cable existentes |  El proyecto no tiene red coaxial; requiere equipos activos y energía en la calle |
| Inalámbrico fijo (FWA) |  Depende de la línea de vista y del espectro |  Despliegue rápido, sin tendido de cable |  Capacidad compartida por celda y sensible a obstáculos; no compite en velocidad con la fibra |

Comparación de tecnologías de acceso.

</div>

**Componentes del sistema.** La Tabla ⟦ref:tab:componentes⟧ lista los componentes activos y de soporte, su función y la especificación mínima que deben cumplir las cotizaciones. Los rubros indican dónde está su costo en el presupuesto de la Sección ⟦ref:sec:presupuesto⟧.

<div id="tab:componentes">

| **Componente** |  **Función** |  **Especificación mínima** | **Rubro** |
|:---|:---|:---|:---|
| OLT XGS-PON |  Terminación de la red óptica y agregación de los sectores |  puertos XGS-PON, 2 enlaces de subida de 10 Gbps, fuentes redundantes, gestión por SNMP o NETCONF | R13 |
| Módulos ópticos |  Interfaz óptica de cada puerto PON |  XGS-PON clase N1 (29 dB), compatibles con la OLT | R14 |
| ONT |  Terminal del cliente |  XGS-PON, puerto de 10 Gbps o 2.5 Gbps, Wi-Fi 6, gestión remota TR-069 | R18 |
| Router de borde |  Salida a internet, CGNAT y doble pila IPv4/IPv6 |  BGP con el proveedor de tránsito, CGNAT para 1,000 clientes, puertos de 10 Gbps | R15 |
| Servidor de gestión |  Autenticación, direccionamiento y monitoreo |  Virtualización con RADIUS, DHCP, DNS caché, monitoreo de red y respaldos | R16 |
| Sistemas comerciales (BSS/OSS) |  Facturación electrónica, gestión de clientes y tickets |  Facturación electrónica autorizada por el SRI, CRM con mesa de ayuda e integración con RADIUS | Gasto de operación |
| Energía y nodo |  Continuidad del servicio ante cortes |  Rack, ODF, UPS en línea y puesta a tierra, con monitoreo remoto del UPS | R17 |
| NOC |  Supervisión de la red y atención de fallas |  Estación de monitoreo en la oficina y turnos de guardia (Sección ⟦ref:sec:operacion⟧) | Gasto de operación |

Componentes del sistema, función, especificación mínima y rubro del presupuesto.

</div>

**Marcas y modelos de referencia.** La Tabla ⟦ref:tab:modelos⟧ propone una marca y un modelo comercial para cada componente. Se eligieron con tres criterios: cumplir la especificación mínima de la Tabla ⟦ref:tab:componentes⟧, acercarse al precio usado en el presupuesto y usar OLT y ONT del mismo fabricante para evitar problemas de compatibilidad. Son la base para pedir cotizaciones. El Plan de Adquisiciones exige dos proveedores, de modo que se acepta un equipo equivalente que cumpla lo mismo.

<div id="tab:modelos">

| **Componente** |  **Marca y modelo** |  **Características que lo justifican** |  **Precio usado** |  **Precio publicado** |
|:---|:---|:---|:---|:---|
| OLT (2) |  V-SOL V3600G2-R ⟦cite:vsol_olt⟧ |  puertos combo XGS-PON y GPON, 4 enlaces de 25 Gbps y 1 de 100 Gbps, chasis de 1U | ,000 | ,500 a 3,000 en equipos similares |
| ONT |  V-SOL HG3110AX ⟦cite:vsol_ont⟧ |  XGS-PON, Wi-Fi 6, 1 puerto de 2.5 Gbps y 3 de 1 Gbps, TR-069 |  |  a 60 al por mayor en equipos similares |
| Router de borde |  MikroTik CCR2116-12G-4S+ ⟦cite:ccr2116⟧ |  núcleos, 4 puertos SFP+ de 10 Gbps (2 OLT, tránsito y 1 libre), doble fuente | ,000 |  sugerido por el fabricante |
| Servidor |  Dell PowerEdge R360 ⟦cite:dell_r360⟧ |  Rack de 1U, un procesador Xeon E, administración remota iDRAC | ,500 | ,527 a 4,399 según la configuración |
| Software de gestión |  Proxmox VE, FreeRADIUS, Unbound y Zabbix |  Virtualización, autenticación, DNS caché y monitoreo, todos de código abierto |  Sin licencia |  Gratuito; el soporte es opcional |
| UPS |  APC Easy UPS SRV3KRA ⟦cite:apc_srv⟧ |  En línea de doble conversión, 3 kVA y 2,400 W, 120 V, rack de 2U |  |  Unos 1,000 en Ecuador |
| Caja NAP |  FiberHome FDP-420E-8 ⟦cite:fdp420⟧ |  IP65, 8 salidas SC/APC, espacio para 2 splitters 1:4, como exige la ampliación |  |  Por cotizar |
| Mufa de sector |  LinkedPRO LP-SCV-48 ⟦cite:lpscv48⟧ |  Domo IP68, 48 empalmes, montaje en poste, admite splitter en bandeja |  |  Por cotizar |
| Cable ADSS |  Corning ADSS de chaqueta sencilla ⟦cite:corning_adss⟧ |  Vano de hasta 100 m, hasta 96 fibras; los vanos del proyecto miden 33 m en promedio |  a 2.10 /m |  Por cotizar |
| Splitters PLC, ODF, rack y conectores |  Sin marca fija |  Splitters según Telcordia GR-1209 y GR-1221; ODF de 96 puertos SC/APC; rack de 42U |  Banco de precios |  Por cotizar |

Marcas y modelos de referencia, con el precio unitario del presupuesto y el publicado, en USD (consulta de diciembre de 2026).

</div>

<figure id="fig:equipos" data-latex-placement="htbp">
<img src="Imgs/Ilustracion_Equipos.png" style="width:82.0%" />
<figcaption>Equipos de acceso y de planta externa. Ilustraciones propias, no a escala.</figcaption>
</figure>

La Figura ⟦ref:fig:equipos⟧ ilustra los equipos de acceso y de planta externa. Tres puntos deben cerrarse antes de comprar. El UPS cuesta unos 100 USD más de lo presupuestado y el servidor puede superar los 2,500 USD según la memoria y los discos; la contingencia del 5% cubre ambos casos. La ficha de la OLT anuncia alimentación doble, pero el proveedor debe confirmar que las fuentes sean redundantes y reemplazables. Y hay que probar una OLT con dos o tres ONT antes de pedir el lote completo.

## Trazado de la Red de Fibra Óptica

La red troncal (Nodo PoP a mufas de sector) y la red de distribución (mufa a cajas NAP) se trazaron poste a poste sobre los 2,672 postes en calle de CENTROSUR, siguiendo los lineamientos de la norma de ARCOTEL (Sección ⟦ref:sec:norma_aerea⟧).

**Grafo de postería.** Se unieron los pares de postes a menos de 90 m cuya línea recta permanece dentro del corredor vial, a menos de 14 m del eje de una vía de OpenStreetMap ⟦cite:osm⟧, de modo que el cable no atraviese manzanas. Cada vano se clasificó según su función y recibió un costo:

- **Vano normal** (hasta 50 m): costo igual a su longitud.

- **Vano largo** (más de 50 m): costo triple, porque exige un poste intermedio.

- **Cruce aéreo de calle** (hasta 35 m): si está a menos de 25 m de una intersección se penaliza con 45 m adicionales; a media cuadra, con 400 m, de acuerdo con la preferencia de ARCOTEL por cruzar en el poste más próximo a la esquina.

- **Cruce por puente** sobre el río: penalización de 60 m, por requerir autorización del GAD y tubería metálica en el puente.

Nueve postes o grupos de postes aislados se enlazaron mediante tramos marcados para verificación en campo.

**Mufas de sector.** En cada uno de los 32 sectores, la mufa con el splitter 1:8 se ubicó en el poste sin transformador que minimiza la suma de las distancias por la red hasta las cajas NAP del sector, más la distancia al Nodo PoP.

**Troncal y distribución.** Ambas redes se trazaron como árboles de Steiner aproximados mediante el algoritmo de Takahashi–Matsuyama. En la troncal, la conexión de cada mufa se penaliza según la profundidad del punto de enganche en el árbol, para evitar rodeos: sin esta penalización, el árbol de menor longitud obligaba a recorrer hasta 4.8 km para llegar a sectores a menos de 1 km del PoP. La red de distribución de cada sector se trazó desde su mufa, con un costo adicional en los vanos que ya llevan cables propios, para no acumular cables en los mismos postes. Cada vano hereda la fase constructiva más temprana de los sectores que sirve, de modo que la fase 1 queda completa sin depender de vanos de la fase 2.

Antes del trazado se fijaron ocho objetivos de diseño. La Tabla ⟦ref:tab:objetivos_red⟧ resume su cumplimiento.

<div id="tab:objetivos_red">

| **Objetivo** |  **Meta** | **Resultado** |  **Estado** |
|:---|:---|:---|:---|
| Conectividad | % de NAP y mufas | 240 de 240 cajas NAP y 32 de 32 mufas conectadas al PoP |  Cumple |
| Vanos de hasta 50 m (ARCOTEL) |  al menos 95% | 99.4%; 7 vanos de 53 a 78 m requieren poste intermedio |  Cumple |
| Cruces a media cuadra |  | 4 cruces de 28 a 34 m, en distribución, forzados por la ubicación de la caja; con penalización de 3000 m persisten 3 |  Parcial |
| Cables propios por vano |  como máximo 3 | 92.5% de los vanos con 1 cable; 1 vano con 3 |  Cumple |
| Presupuesto óptico |  peor caso $`\leq`$ 29 dB con 3 dB de margen | 24.5 dB (PON27-N2); mediana de 24.1 dB |  Cumple |
| Reserva de hilos |  troncal 100%, distribución 50% | 2 hilos por sector en la troncal; cable de 12 hilos para hasta 8 NAP |  Cumple |
| Independencia de fases |  fase 1 sin vanos de fase 2 | Troncal de fase 1: 5.0 km; distribución de fase 1: 14.4 km |  Cumple |
| Mufas fuera de postes con transformador |  | 0 |  Cumple |

Objetivos de diseño del trazado de la red de fibra y su verificación.

</div>

La red resultante ocupa 1,216 vanos (Figura ⟦ref:fig:red_fibra⟧). De ellos, 401 son cruces aéreos junto a una esquina; este conteo incluye los vanos que pasan frente a la boca de una calle transversal. La troncal sale del Nodo PoP y cruza el río por el puente peatonal Santa Lucía, a unos 180 m del nodo; la distribución del sector PON23 usa el puente de la Av. Max Uhle (Figura ⟦ref:fig:red_detalle⟧). Las cantidades de obra se resumen en la Tabla ⟦ref:tab:materiales_red⟧.

Para revisar el trazado calle por calle, las Figuras ⟦ref:fig:red_no⟧ a ⟦ref:fig:red_se⟧ dividen la zona de cobertura en cuatro cuadrantes, con un solape de unos 120 m entre ellos. Las seis vistas comparten la leyenda de la Figura ⟦ref:fig:red_leyenda⟧ y conservan la resolución original, de modo que los códigos se leen al ampliar el PDF. En estas vistas se distinguen los postes que ocupa cada cable, la ubicación de cada mufa y manga, las 240 cajas NAP con su código (sector, número de caja y fase), y la posición exacta de las observaciones de obra.

<figure id="fig:red_leyenda" data-latex-placement="p">
<div class="minipage">
<img src="Imgs/Red_Mapa_General.jpg" style="width:86.0%" />
</div>
<div class="minipage">
<img src="Imgs/Red_Mapa_Detalle.jpg" style="width:86.0%" />
</div>
<div class="minipage">
<img src="Imgs/Red_Mapa_NO.jpg" style="width:86.0%" />
</div>
<div class="minipage">
<img src="Imgs/Red_Mapa_NE.jpg" style="width:86.0%" />
</div>
<div class="minipage">
<img src="Imgs/Red_Mapa_SO.jpg" style="width:86.0%" />
</div>
<div class="minipage">
<img src="Imgs/Red_Mapa_SE.jpg" style="width:86.0%" />
</div>
<img src="Imgs/Red_Leyenda.png" />
<figcaption>Leyenda común de las Figuras ⟦ref:fig:red_fibra⟧ a ⟦ref:fig:red_se⟧.</figcaption>
</figure>

<div id="tab:materiales_red">

| **Rubro**                                        | **Cantidad** |
|:-------------------------------------------------|-------------:|
| Cable ADSS de 96 hilos (salida del PoP)          |      0.02 km |
| Cable ADSS de 48 hilos (troncal)                 |      0.27 km |
| Cable ADSS de 24 hilos (troncal)                 |      0.54 km |
| Cable ADSS de 12 hilos (troncal)                 |      11.0 km |
| Cable ADSS de 12 hilos (distribución)            |      32.0 km |
| Mufas de sector con splitter 1:8                 |           32 |
| Mangas de derivación de la troncal               |           20 |
| Cajas NAP                                        |          240 |
| Postes de CENTROSUR ocupados                     |        1,126 |
| Postes intermedios nuevos (vanos de más de 50 m) |            7 |
| Cruces por puente (permiso del GAD)              |            2 |
| Juegos de herraje (uno por cable y vano)         |        1,308 |
| Puntos de etiquetado (uno por cable y poste)     |        1,392 |

Cantidades de obra de la red de fibra completa (32 sectores). Las longitudes de cable incluyen un 10% por flecha, bajantes y reservas.

</div>

### Observaciones de obra

El trazado deja 16 puntos que no pueden resolverse desde el escritorio y que deben revisarse en campo antes de construir. Están en la capa `Observaciones_``Red` del proyecto de QGIS, con los códigos OB-01 a OB-16 que aparecen en las figuras, y se detallan en la Tabla ⟦ref:tab:observaciones⟧. Se agrupan en cuatro tipos:

- **Vanos largos (OB-01 a OB-07).** Son vanos de 53 a 78 m entre postes existentes, por encima del máximo urbano de 50 m de la norma de ARCOTEL. El algoritmo solo los usó donde no había otro camino razonable: tres están en la troncal sobre la Av. 24 de Mayo y en el sector de la Av. González Suárez, y el resto en la distribución. La solución prevista es instalar un poste intermedio propio o pedir a CENTROSUR que autorice el vano. Si ninguna de las dos es posible, se debe buscar un desvío por la manzana vecina.

- **Cruces aéreos a media cuadra (OB-08 a OB-11).** La norma pide cruzar las calles en el poste más cercano a la esquina. En estos cuatro casos la caja NAP quedó en un poste al que solo se llega cruzando la calzada a mitad de cuadra (cajas PON31-N6, PON19-N6 y PON19-N3, y la distribución del sector PON28). Aunque se multiplicó su penalización por 7.5, tres de los cuatro cruces se mantuvieron y la red creció 340 m, por lo que se optó por dejarlos señalados. En campo hay dos salidas: validar el cruce con CENTROSUR (todos miden menos de 35 m y se tenderían a 6 m de altura) o mover la caja NAP a un poste de la misma acera, revisando que ninguna acometida pase de 150 m.

- **Tramos fuera del corredor vial (OB-12 a OB-14).** Son enlaces de 33 a 36 m hacia postes que no tienen un vecino a lo largo de la calle. Su línea recta se aparta más de 14 m del eje de la vía, y puede pasar sobre un pasaje peatonal, un lote o una calle que no está en OpenStreetMap. Hay que confirmar en campo que el vano no cruza propiedad privada; si lo hace, se reemplaza por un recorrido por la calle.

- **Cruces por puente (OB-15 y OB-16).** Los puentes sobre el río no tienen postes, de modo que el cable debe ir sujeto a la estructura dentro de tubería metálica, lo que requiere autorización del GAD Municipal (Art. 4, num. 15 de la norma de ARCOTEL). OB-15, en el puente peatonal Santa Lucía, es el punto más crítico de la red: por él pasan la troncal y la distribución de los sectores PON01 y PON06, y sin este cruce la troncal hacia el sur tendría rodeos de hasta 4.8 km. Su permiso debe tramitarse antes que el de cualquier otra obra. OB-16 solo afecta a la distribución del sector PON23, que es de fase 2.

<div id="tab:observaciones">

| **Código** |  **Tipo** | **Ubicación (calles cercanas)** |  **Cable** | **Vano (m)** |
|:---|:---|:---|:---|---:|
| OB-01 |  Vano largo | Rayoloma y Emiliano Zapata |  DS-PON20 | 63.5 |
| OB-02 |  Vano largo | Aurelio Mosquera Narváez y Alberto Guerrero Martínez |  Troncal y DS-PON14 | 77.8 |
| OB-03 |  Vano largo | Av. Pumapungo |  DS-PON06 | 71.3 |
| OB-04 |  Vano largo | Av. 24 de Mayo y Popayán |  Troncal | 59.0 |
| OB-05 |  Vano largo | Av. 24 de Mayo y El Zurriago |  Troncal | 64.1 |
| OB-06 |  Vano largo | Av. Max Uhle y El Telégrafo |  DS-PON22 | 71.2 |
| OB-07 |  Vano largo | Av. Max Uhle y Tulcán |  DS-PON22 | 52.9 |
| OB-08 |  Cruce a media cuadra | Río Malacatus y Río Jubones (caja PON31-N6) |  DS-PON31 | 34.3 |
| OB-09 |  Cruce a media cuadra | Cuauctemoc y De los Mayas (caja PON19-N6) |  DS-PON19 | 30.4 |
| OB-10 |  Cruce a media cuadra | Teotihuacán y Nazca (caja PON19-N3) |  DS-PON19 | 32.8 |
| OB-11 |  Cruce a media cuadra | Paseo Huagra Huma y Río Aguarico |  DS-PON28 | 28.2 |
| OB-12 |  Fuera de corredor | Cuauctemoc y De los Mayas |  DS-PON19 | 36.4 |
| OB-13 |  Fuera de corredor | Julio Zaldumbide y Camilo Ponce |  DS-PON26 | 34.5 |
| OB-14 |  Fuera de corredor | El Expreso y Morlaquía |  DS-PON09 | 32.8 |
| OB-15 |  Cruce por puente | Puente Santa Lucía, entre la Av. Pumapungo y la Av. 24 de Mayo |  Troncal, DS-PON01 y DS-PON06 | 76.0 |
| OB-16 |  Cruce por puente | Puente de la Av. Max Uhle |  DS-PON23 | 87.8 |

Observaciones de obra del trazado. Las calles se tomaron de OpenStreetMap y la longitud corresponde al vano observado.

</div>

Las capas del proyecto son `Red_``Fibra`, `Mufas`, `Observaciones_``Red` y `Postes_``Red`. Esta última registra los postes ocupados, con el número de cables propios y los elementos instalados, y sirve de base para la solicitud de arrendamiento a CENTROSUR.

# Volúmenes de Obra y Presupuesto Referencial

El presupuesto de construcción se elaboró con análisis de precios unitarios (APU) en el formato del curso: costo directo de materiales, mano de obra, equipos y transporte, más indirectos y utilidad. Las cantidades salen de las capas del proyecto de QGIS. Todo el cálculo está en el libro `APU_``Presupuesto_``FTTH.xlsx`, que acompaña al informe como anexo digital, con una hoja por rubro y fórmulas que se pueden revisar. Al cambiar un precio en el banco de insumos, se recalculan los APU, el presupuesto, el cronograma valorado y la fórmula polinómica.

## Volúmenes de Obra

La Tabla ⟦ref:tab:volumenes⟧ presenta las cantidades de cada rubro por fase. Su memoria de cálculo, con la capa y el campo de origen de cada cantidad, está en la hoja `Cantidades` del libro. Los criterios principales son:

- **Cable:** longitud de ruta de la capa `Red_``Fibra`, sumada por número de hilos y fase. El 10% adicional por flecha, bajantes y reservas se aplica dentro del APU, no en la cantidad.

- **Fusiones:** 2 hilos por sector en cada cable troncal que los transporta, 9 por mufa de sector (la entrada y las 8 salidas del splitter 1:8) y 1 por caja NAP.

- **Certificación:** 10 hilos por sector, 2 de troncal y 8 de distribución.

- **Postes, puentes y etiquetas:** postes intermedios y cruces por puente de la capa `Observaciones_``Red`, y un punto de etiquetado por cable en cada poste de la capa `Postes_``Red`.

<div id="tab:volumenes">

| **Rubro** |  **Descripción** | **Unidad** | **Fase 1** | **Fase 2** | **Total** |
|:---|:---|:---|---:|---:|---:|
| R01 |  Tendido y tensado de cable ADSS 12 hilos (urbano, vanos de 33 m) | m | 18,606 | 20,492 | 39,098 |
| R02 |  Tendido y tensado de cable ADSS 24 hilos (urbano, vanos de 33 m) | m | 487 | 0 | 487 |
| R03 |  Tendido y tensado de cable ADSS 48 hilos (urbano, vanos de 33 m) | m | 245 | 0 | 245 |
| R04 |  Tendido y tensado de cable ADSS 96 hilos (urbano, vanos de 33 m) | m | 17 | 0 | 17 |
| R05 |  Instalación de mufa de sector con splitter PLC 1:8 (sin fusiones) | u | 16 | 16 | 32 |
| R06 |  Instalación de manga de derivación troncal (sin fusiones) | u | 17 | 3 | 20 |
| R07 |  Suministro e instalación de caja NAP con splitter 1:4 | u | 118 | 122 | 240 |
| R08 |  Fusión de fibra óptica en mufa, manga, caja u ODF | u (hilo) | 428 | 502 | 930 |
| R09 |  Certificación OTDR y de potencia por hilo | u (hilo) | 160 | 160 | 320 |
| R10 |  Etiquetado de cable en poste | u | 678 | 714 | 1,392 |
| R11 |  Plantado de poste de hormigón 12 m (vano mayor a 50 m) | u | 4 | 3 | 7 |
| R12 |  Cruce por puente en tubería metálica galvanizada | m | 76 | 88 | 164 |
| R13 |  Suministro e instalación de OLT XGS-PON 16 puertos | u | 1 | 1 | 2 |
| R14 |  Suministro e instalación de módulo óptico XGS-PON N1 | u | 16 | 16 | 32 |
| R15 |  Suministro y configuración de router de borde | u | 1 | 0 | 1 |
| R16 |  Suministro y configuración de servidor de gestión | u | 1 | 0 | 1 |
| R17 |  Adecuación del Nodo PoP (rack, ODF, UPS, puesta a tierra) | glb | 1 | 0 | 1 |

Volúmenes de obra por fase.

</div>

## Análisis de Precios Unitarios

Cada APU sigue la estructura $`PU = CD \times (1 + \%CI) \times (1 + \%U)`$, con el costo directo $`CD = M + MO + EQ`$:

- **Mano de obra:** jornales reales por categoría del ejemplo de APU del curso, entre 4.22 y 4.95 USD/h. Parten del salario básico unificado de 2026 (482 USD) y de un factor de salario real de 1.37. Deben actualizarse con la tabla de salarios mínimos de la Contraloría.

- **Equipos:** tarifas horarias del camión canasta (28 USD/h) y del kit de tendido (4 USD/h) del ejemplo del curso, más herramienta menor del 5% de la mano de obra.

- **Indirectos y utilidad:** 25% de indirectos y 10% de utilidad en los rubros ejecutados por el contratista de planta externa (R01 a R12), los valores óptimos del curso. En los equipos y en las altas de clientes, que el ISP compra e instala directamente (R13 a R18), solo se carga un 10% por importación, fletes y administración.

- **Rendimiento del tendido:** se adoptaron 500 m por jornada en lugar de los 1000 m del ejemplo del curso, que corresponde a vanos de 100 m. En la zona del proyecto el vano medio es de 33 m, de modo que la cuadrilla se detiene tres veces más a menudo, y el mismo rendimiento se usó en el cronograma. Por la misma razón, el APU incluye 0.033 juegos de herraje por metro, calculados con los 1,308 juegos de la red trazada.

La Tabla ⟦ref:tab:apu_resumen⟧ resume los 18 APU, y el Anexo ⟦ref:sec:anexo_apu⟧ presenta cada uno completo. El precio del tendido de cable de 12 hilos, de 2.83 USD/m, es cercano al de 2.80 USD/m del ejemplo de 48 hilos del curso. El cable es más barato, pero los vanos cortos exigen más herrajes y más horas de cuadrilla por metro.

<div id="tab:apu_resumen">

| **Rubro** |  **Descripción** | **Unid.** | **M** | **MO** | **EQ** | **CD** | **PU** |
|:---|:---|:---|---:|---:|---:|---:|---:|
| R01 |  Tendido y tensado de cable ADSS 12 hilos (urbano, vanos de 33 m) | m | 1.18 | 0.36 | 0.53 | 2.06 | 2.83 |
| R02 |  Tendido y tensado de cable ADSS 24 hilos (urbano, vanos de 33 m) | m | 1.45 | 0.36 | 0.53 | 2.34 | 3.21 |
| R03 |  Tendido y tensado de cable ADSS 48 hilos (urbano, vanos de 33 m) | m | 1.89 | 0.36 | 0.53 | 2.78 | 3.82 |
| R04 |  Tendido y tensado de cable ADSS 96 hilos (urbano, vanos de 33 m) | m | 2.88 | 0.36 | 0.53 | 3.77 | 5.18 |
| R05 |  Instalación de mufa de sector con splitter PLC 1:8 (sin fusiones) | u | 112.00 | 36.68 | 29.83 | 178.51 | 245.46 |
| R06 |  Instalación de manga de derivación troncal (sin fusiones) | u | 100.00 | 27.51 | 29.38 | 156.89 | 215.72 |
| R07 |  Suministro e instalación de caja NAP con splitter 1:4 | u | 38.00 | 8.67 | 28.43 | 75.10 | 103.27 |
| R08 |  Fusión de fibra óptica en mufa, manga, caja u ODF | u (hilo) | 0.10 | 1.38 | 1.27 | 2.74 | 3.77 |
| R09 |  Certificación OTDR y de potencia por hilo | u (hilo) | 0.00 | 2.29 | 2.61 | 4.91 | 6.75 |
| R10 |  Etiquetado de cable en poste | u | 0.80 | 0.43 | 0.02 | 1.26 | 1.73 |
| R11 |  Plantado de poste de hormigón 12 m (vano mayor a 50 m) | u | 315.00 | 44.58 | 82.23 | 441.81 | 607.49 |
| R12 |  Cruce por puente en tubería metálica galvanizada | m | 14.10 | 4.63 | 7.71 | 26.44 | 36.35 |
| R13 |  Suministro e instalación de OLT XGS-PON 16 puertos | u | 3,050.00 | 73.36 | 3.67 | 3,127.03 | 3,439.73 |
| R14 |  Suministro e instalación de módulo óptico XGS-PON N1 | u | 300.00 | 1.24 | 0.06 | 301.30 | 331.43 |
| R15 |  Suministro y configuración de router de borde | u | 1,000.00 | 39.60 | 1.98 | 1,041.58 | 1,145.74 |
| R16 |  Suministro y configuración de servidor de gestión | u | 2,500.00 | 79.20 | 3.96 | 2,583.16 | 2,841.48 |
| R17 |  Adecuación del Nodo PoP (rack, ODF, UPS, puesta a tierra) | glb | 2,000.00 | 213.60 | 50.68 | 2,264.28 | 2,490.71 |
| R18 |  Instalación de acometida (80 m) y ONT por cliente | u | 74.40 | 19.85 | 23.89 | 118.15 | 129.96 |

Resumen de los análisis de precios unitarios (USD sin IVA): materiales (M), mano de obra (MO), equipos (EQ), costo directo (CD) y precio unitario (PU).

</div>

**Fuentes de precios.** El banco de insumos (hoja `Insumos`) indica la fuente y el estado de cada precio:

- **Del ejemplo de APU del curso:** cable de 48 hilos, herrajes de suspensión y retención, raquetas de reserva, salarios y equipos.

- **Rangos de mercado:** la OLT y la ONT, con precios de distribuidores mayoristas y de fabricantes.

- **Presupuestos referenciales de CNEL EP:** el poste de hormigón.

- **Estimados para cotizar:** el resto, en particular el cable de 12, 24 y 96 hilos, las cajas NAP y las mufas. Son los valores que más pueden cambiar el presupuesto, porque los materiales representan el 55% del costo directo de la planta externa. Deben reemplazarse por cotizaciones de dos proveedores, como exige el Plan de Adquisiciones.

## Presupuesto Referencial

La Tabla ⟦ref:tab:presupuesto⟧ presenta el presupuesto de construcción por fase. La red completa cuesta 192,440 USD sin IVA (221,306 USD con IVA): 99,302 USD en la fase 1 y 93,137 USD en la fase 2. Aparte se reserva una contingencia del 5% (9,622 USD), que solo se usa si ocurre alguno de los riesgos previstos. La planta externa representa el 88% del total. Los rubros de mayor peso son el tendido de cable de 12 hilos (110,647 USD) y las cajas NAP (24,785 USD).

<div id="tab:presupuesto">

<table>
<caption>Presupuesto referencial de construcción (USD). PU sin IVA; los totales por fase son cantidad por PU.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>Rubro</strong></th>
<th style="text-align: left;"> <strong>Descripción</strong></th>
<th style="text-align: left;"><strong>Unid.</strong></th>
<th style="text-align: right;"><strong>PU</strong></th>
<th style="text-align: right;"><strong>Fase 1</strong></th>
<th style="text-align: right;"><strong>Fase 2</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td colspan="6" style="text-align: left;"><strong>Planta externa</strong></td>
</tr>
<tr>
<td style="text-align: left;">R01</td>
<td style="text-align: left;"> Tendido y tensado de cable ADSS 12 hilos (urbano, vanos de 33 m)</td>
<td style="text-align: left;">m</td>
<td style="text-align: right;">2.83</td>
<td style="text-align: right;">52,655</td>
<td style="text-align: right;">57,992</td>
</tr>
<tr>
<td style="text-align: left;">R02</td>
<td style="text-align: left;"> Tendido y tensado de cable ADSS 24 hilos (urbano, vanos de 33 m)</td>
<td style="text-align: left;">m</td>
<td style="text-align: right;">3.21</td>
<td style="text-align: right;">1,563</td>
<td style="text-align: right;">0</td>
</tr>
<tr>
<td style="text-align: left;">R03</td>
<td style="text-align: left;"> Tendido y tensado de cable ADSS 48 hilos (urbano, vanos de 33 m)</td>
<td style="text-align: left;">m</td>
<td style="text-align: right;">3.82</td>
<td style="text-align: right;">936</td>
<td style="text-align: right;">0</td>
</tr>
<tr>
<td style="text-align: left;">R04</td>
<td style="text-align: left;"> Tendido y tensado de cable ADSS 96 hilos (urbano, vanos de 33 m)</td>
<td style="text-align: left;">m</td>
<td style="text-align: right;">5.18</td>
<td style="text-align: right;">88</td>
<td style="text-align: right;">0</td>
</tr>
<tr>
<td style="text-align: left;">R05</td>
<td style="text-align: left;"> Instalación de mufa de sector con splitter PLC 1:8 (sin fusiones)</td>
<td style="text-align: left;">u</td>
<td style="text-align: right;">245.46</td>
<td style="text-align: right;">3,927</td>
<td style="text-align: right;">3,927</td>
</tr>
<tr>
<td style="text-align: left;">R06</td>
<td style="text-align: left;"> Instalación de manga de derivación troncal (sin fusiones)</td>
<td style="text-align: left;">u</td>
<td style="text-align: right;">215.72</td>
<td style="text-align: right;">3,667</td>
<td style="text-align: right;">647</td>
</tr>
<tr>
<td style="text-align: left;">R07</td>
<td style="text-align: left;"> Suministro e instalación de caja NAP con splitter 1:4</td>
<td style="text-align: left;">u</td>
<td style="text-align: right;">103.27</td>
<td style="text-align: right;">12,186</td>
<td style="text-align: right;">12,599</td>
</tr>
<tr>
<td style="text-align: left;">R08</td>
<td style="text-align: left;"> Fusión de fibra óptica en mufa, manga, caja u ODF</td>
<td style="text-align: left;">u (hilo)</td>
<td style="text-align: right;">3.77</td>
<td style="text-align: right;">1,614</td>
<td style="text-align: right;">1,893</td>
</tr>
<tr>
<td style="text-align: left;">R09</td>
<td style="text-align: left;"> Certificación OTDR y de potencia por hilo</td>
<td style="text-align: left;">u (hilo)</td>
<td style="text-align: right;">6.75</td>
<td style="text-align: right;">1,080</td>
<td style="text-align: right;">1,080</td>
</tr>
<tr>
<td style="text-align: left;">R10</td>
<td style="text-align: left;"> Etiquetado de cable en poste</td>
<td style="text-align: left;">u</td>
<td style="text-align: right;">1.73</td>
<td style="text-align: right;">1,173</td>
<td style="text-align: right;">1,235</td>
</tr>
<tr>
<td style="text-align: left;">R11</td>
<td style="text-align: left;"> Plantado de poste de hormigón 12 m (vano mayor a 50 m)</td>
<td style="text-align: left;">u</td>
<td style="text-align: right;">607.49</td>
<td style="text-align: right;">2,430</td>
<td style="text-align: right;">1,822</td>
</tr>
<tr>
<td style="text-align: left;">R12</td>
<td style="text-align: left;"> Cruce por puente en tubería metálica galvanizada</td>
<td style="text-align: left;">m</td>
<td style="text-align: right;">36.35</td>
<td style="text-align: right;">2,763</td>
<td style="text-align: right;">3,199</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;">Subtotal planta externa</td>
<td style="text-align: right;">,082</td>
<td style="text-align: right;">84,395</td>
</tr>
<tr>
<td colspan="6" style="text-align: left;"><strong>Cabecera (Nodo PoP)</strong></td>
</tr>
<tr>
<td style="text-align: left;">R13</td>
<td style="text-align: left;"> Suministro e instalación de OLT XGS-PON 16 puertos</td>
<td style="text-align: left;">u</td>
<td style="text-align: right;">3,439.73</td>
<td style="text-align: right;">3,440</td>
<td style="text-align: right;">3,440</td>
</tr>
<tr>
<td style="text-align: left;">R14</td>
<td style="text-align: left;"> Suministro e instalación de módulo óptico XGS-PON N1</td>
<td style="text-align: left;">u</td>
<td style="text-align: right;">331.43</td>
<td style="text-align: right;">5,303</td>
<td style="text-align: right;">5,303</td>
</tr>
<tr>
<td style="text-align: left;">R15</td>
<td style="text-align: left;"> Suministro y configuración de router de borde</td>
<td style="text-align: left;">u</td>
<td style="text-align: right;">1,145.74</td>
<td style="text-align: right;">1,146</td>
<td style="text-align: right;">0</td>
</tr>
<tr>
<td style="text-align: left;">R16</td>
<td style="text-align: left;"> Suministro y configuración de servidor de gestión</td>
<td style="text-align: left;">u</td>
<td style="text-align: right;">2,841.48</td>
<td style="text-align: right;">2,841</td>
<td style="text-align: right;">0</td>
</tr>
<tr>
<td style="text-align: left;">R17</td>
<td style="text-align: left;"> Adecuación del Nodo PoP (rack, ODF, UPS, puesta a tierra)</td>
<td style="text-align: left;">glb</td>
<td style="text-align: right;">2,490.71</td>
<td style="text-align: right;">2,491</td>
<td style="text-align: right;">0</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;">Subtotal cabecera (Nodo PoP)</td>
<td style="text-align: right;">,221</td>
<td style="text-align: right;">8,743</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><strong>Subtotal construcción</strong></td>
<td style="text-align: right;"> <strong>99,302</strong></td>
<td style="text-align: right;"><strong>93,137</strong></td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><strong>IVA (15%)</strong></td>
<td style="text-align: right;"> <strong>14,895</strong></td>
<td style="text-align: right;"><strong>13,971</strong></td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><strong>Total con IVA</strong></td>
<td style="text-align: right;"> <strong>114,198</strong></td>
<td style="text-align: right;"><strong>107,108</strong></td>
</tr>
<tr>
<td colspan="4" style="text-align: left;">Contingencia (5% del subtotal, sin IVA; reserva aparte del presupuesto)</td>
<td style="text-align: right;">,965</td>
<td style="text-align: right;">4,657</td>
</tr>
</tbody>
</table>

</div>

Además de la construcción, cada alta de cliente requiere una acometida de unos 80 m y una ONT XGS-PON, con un costo de 129.96 USD sin IVA (rubro R18). Con las metas de captación de la Tabla ⟦ref:tab:captacion⟧, las altas suman 35,479 USD en el año 1, 55,493 USD en el año 2 y 64,980 USD en el año 3. Estos montos se tratarán como inversión por cliente en el análisis de rentabilidad.

## Fórmula Polinómica de Reajuste

La obra de planta externa se contrataría por precios unitarios, de modo que su valor se reajusta con la fórmula polinómica. Sus coeficientes salen de la participación de cada componente en el costo directo de los rubros R01 a R12:
``` math
\begin{equation}
P_r = P_o \left( 0.177\,\frac{B_1}{B_o} + 0.199\,\frac{C_1}{C_o} + 0.352\,\frac{D_1}{D_o} + 0.272\,\frac{E_1}{E_o} \right)
\end{equation}
```
donde $`B`$ es la mano de obra (salarios de la cuadrilla tipo), $`C`$ el cable de fibra óptica, $`D`$ los herrajes, cajas y accesorios, y $`E`$ el equipo y el transporte, con los índices de precios de la construcción que publica el INEC. A diferencia del ejemplo del curso, en este proyecto los herrajes y accesorios pesan más que el cable, porque los vanos urbanos son cortos.

# Plan de Implementación y Cronograma

El plan de implementación cubre la construcción y puesta en marcha del ISP: desde la aprobación del diseño y del financiamiento (semana 0) hasta que los 32 sectores quedan en servicio. Corresponde al paquete 4.3 de la EDT y sigue la estrategia de despliegue por fases de la Sección ⟦ref:sec:fases⟧: los sectores PON01 a PON16 se construyen antes del lanzamiento y los sectores PON17 a PON32 durante el primer año de operación.

Las duraciones se estimaron con los siguientes supuestos:

- **Trámites:** el límite superior de los plazos de la matriz de trámites: 60 días para el Registro SAI, 45 días para los permisos del GAD y 30 días para el contrato de arriendo con CENTROSUR, redondeados a semanas.

- **Adquisiciones:** 3 semanas para cotizar con dos proveedores y adjudicar (Plan de Adquisiciones), 8 semanas para recibir los equipos activos importados y 5 semanas para los materiales pasivos.

- **Planta externa:** una cuadrilla de cuatro técnicos tiende unos 500 m diarios de cable aéreo con sus herrajes. La troncal de la fase 1 (5.0 km) requiere una cuadrilla durante 2 semanas, y la distribución (14.4 km, 118 cajas NAP y 16 mufas), dos cuadrillas durante 5 semanas.

- **Fase 2:** se inicia 30 semanas después del lanzamiento, de modo que los 32 sectores estén en servicio antes de que la demanda del año 2 requiera más de 16 puertos PON (Tabla ⟦ref:tab:demanda⟧).

La Tabla ⟦ref:tab:cronograma⟧ detalla las actividades, sus dependencias y los recursos asignados. Los tiempos de inicio, fin y holgura se obtuvieron con el método de la ruta crítica (CPM), y la Figura ⟦ref:fig:gantt⟧ presenta el diagrama de Gantt resultante.

<div id="tab:cronograma">

| **ID** |  **Actividad** | **Dur.** | **Pred.** | **Inicio** | **Fin** | **Holg.** |  **Recursos** |
|:---|:---|---:|:---|---:|---:|---:|:---|
| A |  **Constitución de la compañía y RUC** | 4 | – | 0 | 4 | 0 |  Gerente, abogado externo |
| B |  Registro SAI en ARCOTEL | 9 | A | 4 | 13 | 3 |  Gerente, asesor regulatorio |
| C |  Registro ambiental en el SUIA | 2 | A | 4 | 6 | 16 |  Asesor ambiental externo |
| D |  **Levantamiento de campo fase 1 y observaciones** | 3 | – | 0 | 3 | 0 |  Jefe técnico, 2 técnicos |
| E |  **Ajuste del diseño y planos de obra** | 2 | D | 3 | 5 | 0 |  Jefe técnico |
| F |  Contrato de arriendo de postes (CENTROSUR) | 5 | A, E | 5 | 10 | 2 |  Gerente, jefe técnico |
| G |  **Permisos GAD y puente Santa Lucía** | 7 | A, E | 5 | 12 | 0 |  Jefe técnico, abogado externo |
| H |  **Cotización y adjudicación (2 proveedores)** | 3 | A | 4 | 7 | 0 |  Gerente, jefe técnico |
| I |  Suministro de OLT, router de borde y servidores | 8 | H | 7 | 15 | 2 |  Proveedor de equipos |
| J |  **Suministro de cable ADSS, NAP, mufas y herrajes** | 5 | H | 7 | 12 | 0 |  Proveedor de materiales |
| K |  Contrato de tránsito IP mayorista (5 Gbps) | 4 | A | 4 | 8 | 14 |  Gerente |
| L |  Adecuación del PoP (rack, energía, UPS) | 3 | A | 4 | 7 | 10 |  Contratista eléctrico |
| M |  Instalación y configuración de OLT, router y gestión | 2 | I, L | 15 | 17 | 2 |  Jefe técnico, integrador |
| N |  Tendido de troncal fase 1 (5.0 km) | 2 | F, G, J | 12 | 14 | 3 |  Contratista: 1 cuadrilla |
| O |  **Tendido de distribución fase 1 (14.4 km, 118 NAP)** | 5 | F, G, J | 12 | 17 | 0 |  Contratista: 2 cuadrillas |
| P |  **Empalmes de mufas y mangas fase 1** | 2 | N, O | 17 | 19 | 0 |  Empalmador con fusionadora |
| Q |  **Pruebas OTDR/OLTS y certificación fase 1** | 2 | P, M | 19 | 21 | 0 |  Jefe técnico, técnico OTDR |
| R |  **Documentación as-built fase 1** | 1 | Q | 21 | 22 | 0 |  Jefe técnico |
| S |  Selección y capacitación del personal | 4 | A | 4 | 8 | 14 |  Gerente |
| T |  Campaña de preventa | 6 | B | 13 | 19 | 3 |  Ejecutivo comercial |
| U |  **Hito:** lanzamiento comercial (16 sectores) | 0 | R, B, C, K, S, T | 22 | 22 | 0 |  – |
| V |  Altas de clientes del año 1 (250) | 52 | U | 22 | 74 | – |  Técnicos de instalación |
| W |  Permisos fase 2 y puente Max Uhle | 7 | U+30 | 52 | 59 | 6 |  Jefe técnico, abogado externo |
| X |  Suministro fase 2 y 2.ª OLT | 5 | U+30 | 52 | 57 | 8 |  Proveedores |
| Y |  Tendido fase 2 (5.8 km troncal, 14.7 km dist.) | 6 | W, X | 59 | 65 | 6 |  Contratista: 3 cuadrillas |
| Z |  Empalmes, pruebas y as-built fase 2 | 3 | Y | 65 | 68 | 6 |  Jefe técnico, empalmador |
| AA |  **Hito:** 32 sectores en servicio | 0 | Z | 68 | 68 | 6 |  – |

Actividades del plan de implementación. Duraciones, inicio, fin y holgura en semanas desde la aprobación del proyecto. En negrita, las actividades de la ruta crítica. “U+30” indica que la actividad empieza 30 semanas después del lanzamiento.

</div>

<figure id="fig:gantt" data-latex-placement="htbp">
<img src="Imgs/Gantt_Implementacion.png" />
<figcaption>Diagrama de Gantt del plan de implementación. Las barras con borde rojo forman la ruta crítica; las barras grises delgadas, la holgura de cada actividad.</figcaption>
</figure>

**Hitos.** El cronograma tiene cinco hitos de control:

- Semana 4: compañía constituida, con RUC.

- Semana 12: permisos del GAD, contrato con CENTROSUR y materiales en bodega; empieza la obra de planta externa.

- Semana 13: Registro SAI otorgado por ARCOTEL; empieza la preventa.

- Semana 22: **lanzamiento comercial** en los 16 sectores de la fase 1 (3,817 viviendas).

- Semana 68: **32 sectores en servicio** (7,592 viviendas), 46 semanas después del lanzamiento y 6 semanas antes de que empiece el segundo año de operación.

**Ruta crítica.** Dos cadenas sin holgura llegan juntas a la semana 12 y fijan el inicio de la obra. La primera es la de habilitación y compras: constitución de la compañía, adjudicación y suministro de materiales pasivos (A–H–J). La segunda es la de ingeniería y permisos: levantamiento de campo, planos de obra y permisos del GAD (D–E–G). Desde ahí, la ruta continúa con el tendido de la distribución, los empalmes, las pruebas y la documentación as-built (O–P–Q–R) hasta el lanzamiento en la semana 22, unos cinco meses después del inicio. El Registro SAI tiene 3 semanas de holgura, y la llegada de la OLT y el contrato con CENTROSUR, 2 semanas cada uno.

El permiso del GAD es la actividad crítica con mayor incertidumbre, porque incluye el cruce por el puente Santa Lucía (observación OB-15), del que depende toda la troncal hacia el sur. Cada semana de retraso en este permiso retrasa una semana el lanzamiento. Para reducir este riesgo, la solicitud se presentará con los planos preliminares del proyecto de QGIS en paralelo con el levantamiento de campo, y la troncal se tenderá primero en los tramos que no dependen del puente.

**Recursos y costos.** La construcción se contrata con un contratista de planta externa: una cuadrilla para la troncal y dos para la distribución en la fase 1, y tres cuadrillas en la fase 2 para cumplir el plazo con el doble de metrado. El personal propio (Sección ⟦ref:sec:organigrama⟧) se encarga del levantamiento, la supervisión de obra, las pruebas y la operación. El presupuesto de la Sección ⟦ref:sec:presupuesto⟧ se repartió en las semanas de cada actividad del diagrama de Gantt para obtener el cronograma valorado (Tabla ⟦ref:tab:valorado⟧). La fase 1 (99,302 USD sin IVA) se ejecuta casi entera entre las semanas 12 y 21, cuando se construye la planta externa. La fase 2 (93,137 USD) se ejecuta entre las semanas 59 y 68, con ingresos de operación.

<div id="tab:valorado">

| **Periodo** | **Semanas** | **Monto (USD)** | **Acumulado (USD)** | **Avance** |
|:------------|:------------|----------------:|--------------------:|-----------:|
| P2          | 4–8         |           2,491 |               2,491 |       1.3% |
| P4          | 12–16       |          75,680 |              78,171 |      40.6% |
| P5          | 16–20       |          20,591 |              98,762 |      51.3% |
| P6          | 20–24       |             540 |              99,302 |      51.6% |
| P15         | 56–60       |          13,570 |             112,873 |      58.7% |
| P16         | 60–64       |          54,282 |             167,154 |      86.9% |
| P17         | 64–68       |          25,286 |             192,440 |     100.0% |

Cronograma valorado de la construcción, en periodos de 4 semanas (USD sin IVA). Se omiten los periodos sin obra. El detalle por rubro está en la hoja `Cronograma_``valorado` del libro de cálculo.

</div>

# Organigrama para la Operación del ISP

La estructura de operación es funcional y pequeña, acorde con un ISP de unos 1,000 clientes. El Gerente General dirige tres áreas: técnica, comercial y administrativa-financiera (Figura ⟦ref:fig:organigrama⟧). La contabilidad, la asesoría legal y regulatoria y la construcción de planta externa se contratan como servicios externos, porque su carga de trabajo no justifica personal de planta. La dotación crece con la base de clientes: 7 personas en el año 1 (250 clientes) y 12 en el año 3 (960 clientes), unos 80 clientes por empleado.

<figure id="fig:organigrama" data-latex-placement="htbp">
<img src="Imgs/Organigrama_ISP.png" />
<figcaption>Organigrama para la operación del ISP, con la dotación de cada cargo en el año 1 y en el año 3.</figcaption>
</figure>

La dotación de cada área se calculó con estos criterios:

- **Instalaciones:** una pareja de técnicos realiza de 3 a 4 instalaciones (acometida y ONT) por día. Las 250 altas del año 1, una por día hábil en promedio, las cubre una pareja, con apoyo del contratista en los picos de la preventa. En el año 3 la base de 960 clientes y unos 40 km de cable exigen una segunda pareja dedicada al mantenimiento, la atención de fallas y la instalación de splitters 1:4 adicionales en las cajas NAP.

- **Atención al cliente:** el plan comercial ofrece soporte técnico local las 24 horas (Sección ⟦ref:sec:comercializacion⟧). En horario de oficina lo prestan los agentes de nivel 1; fuera de él, una guardia rotativa del área técnica atiende las alarmas de la OLT y las fallas masivas. El segundo agente se incorpora cuando la base supera los 600 clientes.

- **Red y NOC:** el técnico de NOC se incorpora en el año 2, cuando los 32 sectores ya están en servicio, para monitorear la OLT y el enrutador de borde y resolver los casos que escalan desde el nivel 1.

- **Ventas:** la preventa y el primer año los maneja el coordinador comercial. Un ejecutivo de ventas se suma en el año 2 para sostener la captación de unos 350 clientes netos por año.

La Tabla ⟦ref:tab:funciones⟧ resume el manual de funciones y el perfil de cada cargo.

<div id="tab:funciones">

<table>
<caption>Manual de funciones y perfiles de los cargos de operación del ISP.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>Cargo</strong></th>
<th style="text-align: left;"> <strong>Reporta a</strong></th>
<th style="text-align: left;"><strong>Funciones principales</strong></th>
<th style="text-align: left;"> <strong>Perfil</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Gerente General</td>
<td style="text-align: left;"> Junta de accionistas</td>
<td style="text-align: left;">Representación legal, relación con ARCOTEL, CENTROSUR y el GAD, aprobación de compras y presupuesto, seguimiento de indicadores y responsable del tratamiento de datos personales (LOPDP).</td>
<td style="text-align: left;"> Ingeniero en Telecomunicaciones o administrador con 5 años en gestión de proyectos o empresas de servicios.</td>
</tr>
<tr>
<td style="text-align: left;">Jefe Técnico y de Red</td>
<td style="text-align: left;"> Gerente General</td>
<td style="text-align: left;">Diseño y documentación de la red, supervisión de obra y de contratistas, configuración de OLT, enrutamiento BGP/OSPF y CGNAT, pruebas de aceptación y gestión de inventario de planta.</td>
<td style="text-align: left;"> Ingeniero en Telecomunicaciones con 3 años en redes GPON/XGS-PON e IP.</td>
</tr>
<tr>
<td style="text-align: left;">Técnico de NOC y soporte nivel 2</td>
<td style="text-align: left;"> Jefe Técnico</td>
<td style="text-align: left;">Monitoreo de la red, gestión de alarmas, aprovisionamiento de ONT, diagnóstico remoto y escalamiento de fallas.</td>
<td style="text-align: left;"> Tecnólogo en redes con 2 años en centros de operación o soporte ISP.</td>
</tr>
<tr>
<td style="text-align: left;">Técnicos de instalación y mantenimiento</td>
<td style="text-align: left;"> Jefe Técnico</td>
<td style="text-align: left;">Instalación de acometidas y ONT, empalmes, mediciones de potencia, mantenimiento preventivo y correctivo de planta externa y guardia rotativa.</td>
<td style="text-align: left;"> Bachiller técnico o tecnólogo con certificación en fibra óptica y trabajo en altura; licencia de conducir.</td>
</tr>
<tr>
<td style="text-align: left;">Coordinador Comercial y de Atención al Cliente</td>
<td style="text-align: left;"> Gerente General</td>
<td style="text-align: left;">Plan de comercialización, metas de captación, contratos de adhesión, gestión de reclamos y medición de satisfacción.</td>
<td style="text-align: left;"> Profesional en marketing o administración con 3 años en ventas de servicios.</td>
</tr>
<tr>
<td style="text-align: left;">Ejecutivo de ventas</td>
<td style="text-align: left;"> Coordinador Comercial</td>
<td style="text-align: left;">Venta directa en la zona, preventa por sectores, registro de contratos y agendamiento de instalaciones.</td>
<td style="text-align: left;"> Bachiller o estudiante universitario con experiencia en ventas de campo.</td>
</tr>
<tr>
<td style="text-align: left;">Agentes de atención y soporte nivel 1</td>
<td style="text-align: left;"> Coordinador Comercial</td>
<td style="text-align: left;">Atención telefónica y por redes sociales, registro de tickets, soporte básico y cobranza preventiva.</td>
<td style="text-align: left;"> Bachiller con conocimientos de redes domésticas y servicio al cliente.</td>
</tr>
<tr>
<td style="text-align: left;">Asistente Administrativo y Financiero</td>
<td style="text-align: left;"> Gerente General</td>
<td style="text-align: left;">Facturación electrónica, cobranza, pagos a proveedores, nómina, apoyo al contador y archivo de contratos.</td>
<td style="text-align: left;"> Tecnólogo o licenciado en contabilidad con 2 años de experiencia.</td>
</tr>
<tr>
<td style="text-align: left;"><p>Contador (externo)</p></td>
<td style="text-align: left;"> Gerente General</td>
<td style="text-align: left;">Declaraciones al SRI, estados financieros y contribución a ARCOTEL.</td>
<td style="text-align: left;"> Contador público autorizado.</td>
</tr>
<tr>
<td style="text-align: left;">Asesor legal y regulatorio (externo)</td>
<td style="text-align: left;"> Gerente General</td>
<td style="text-align: left;">Registro SAI, contratos con CENTROSUR y el GAD, cumplimiento de la LOPDP y reportes regulatorios.</td>
<td style="text-align: left;"> Abogado con experiencia en telecomunicaciones.</td>
</tr>
<tr>
<td style="text-align: left;">Contratistas de planta externa</td>
<td style="text-align: left;"> Jefe Técnico</td>
<td style="text-align: left;">Construcción de las fases 1 y 2 y ampliaciones de red.</td>
<td style="text-align: left;"> Empresas calificadas por CENTROSUR para trabajo en postería.</td>
</tr>
</tbody>
</table>

</div>

# Plan de Operación del ISP

El plan de operación define cómo el personal de la Sección ⟦ref:sec:organigrama⟧ instala, atiende, mantiene y hace crecer la red una vez lanzado el servicio. Establece los procesos, los niveles de servicio (SLA) que el ISP ofrece a sus clientes y los indicadores (KPI) con los que se controla la operación.

## Procesos de Operación

**Alta de clientes.** El proceso va de la venta hasta la verificación del servicio:

1.  **Verificación de cobertura:** el ejecutivo comprueba en el inventario de red que la vivienda está asignada a una caja NAP con un puerto libre.

2.  **Contrato:** se firma el contrato de adhesión en formato digital, con el consentimiento para el tratamiento de datos personales (LOPDP).

3.  **Agendamiento:** la instalación se agenda en un plazo máximo de 72 horas hábiles.

4.  **Instalación:** la acometida se tiende adosada a la red de distribución hasta el poste más cercano e ingresa al predio a 3 m de altura (misma acera) o 6 m (acera opuesta), según la norma de ARCOTEL (Sección ⟦ref:sec:norma_aerea⟧). El técnico de NOC aprovisiona la ONT en la VLAN del plan y con su prefijo IPv6.

5.  **Aceptación:** la potencia medida en la ONT debe quedar dentro de 2 dB del valor calculado con el presupuesto óptico de su caja NAP.

6.  **Registro:** se registran la caja, el puerto, el splitter y la potencia medida en la ficha del cliente y en el inventario de red.

7.  **Verificación:** el área comercial llama al cliente a los 7 días para confirmar la calidad del servicio.

<figure id="fig:alta" data-latex-placement="htbp">
<p><img src="Imgs/Esquema_Alta_Cliente.png" style="width:98.0%" alt="image" /></p>
<figcaption>Proceso de alta de un cliente y responsable de cada paso.</figcaption>
</figure>

**Soporte técnico en tres niveles.**

- **Nivel 1:** los agentes atienden por teléfono, WhatsApp y redes sociales de lunes a sábado de 08:00 a 20:00. Registran el ticket y resuelven problemas básicos como la configuración del Wi-Fi o el reinicio de la ONT.

- **Nivel 2:** el técnico de NOC diagnostica de forma remota el estado de la ONT, la potencia óptica y las alarmas del puerto PON. Si la falla es física, despacha a los técnicos de campo.

- **Nivel 3:** el jefe técnico, con el soporte del fabricante de la OLT, atiende las fallas de equipos activos, de enrutamiento y del proveedor de tránsito.

- **Fuera del horario de oficina:** un técnico de guardia rotativa atiende las alarmas de la OLT y las fallas masivas.

**Gestión de fallas.** Cada falla se clasifica por su alcance, que fija su prioridad y su plazo de reparación (Tabla ⟦ref:tab:sla⟧):

- **Masiva:** afecta a la OLT, a la troncal o al enlace de tránsito.

- **De sector:** afecta a una mufa, a un cable de distribución o a un puerto PON.

- **Individual:** afecta a una acometida o a una ONT.

Las fallas de planta externa se localizan con el OTDR, comparando la traza con la registrada en la documentación as-built.

**Mantenimiento.**

- **Preventivo:** recorrido trimestral de la planta externa de cada sector, para revisar tensión, herrajes, etiquetas, reservas y cajas NAP; prueba mensual de las baterías de la UPS del Nodo PoP; respaldo semanal de la configuración de la OLT y del enrutador.

- **Actualizaciones de firmware:** en ventanas de 00:00 a 05:00, avisadas a los clientes con 48 horas de anticipación.

- **Correctivo:** según la prioridad de la falla. Para no depender del proveedor en una reparación urgente, se mantiene un inventario mínimo de repuestos: 500 m de cable de 12 hilos, 2 mufas, 10 cajas NAP, 20 ONT y un módulo XGS-PON por cada 16 en uso. Se dispone además de fusionadora, OTDR, medidor de potencia PON y kit de limpieza de conectores.

**Gestión de capacidad.** El NOC revisa cada mes tres umbrales:

- Si el enlace de tránsito supera el 70% de utilización en la hora pico durante tres días, se amplía al siguiente escalón de la Tabla ⟦ref:tab:wan⟧.

- Si un puerto PON supera 24 de sus 32 clientes, se planifica la densificación del sector.

- Si una caja NAP tiene 3 de sus 4 puertos ocupados, se prevé un splitter adicional o la reasignación de viviendas a una caja vecina (Tabla ⟦ref:tab:demanda⟧).

**Cumplimiento regulatorio.** El asesor regulatorio y el gerente general presentan los reportes de calidad y la contribución a ARCOTEL. También mantienen el etiquetado de cables y cajas y retiran las acometidas de los clientes dados de baja, como exige la norma de redes aéreas ⟦cite:arcotel_aereas⟧.

## Niveles de Servicio (SLA)

La Tabla ⟦ref:tab:sla⟧ resume los compromisos con los clientes. Si la disponibilidad mensual queda por debajo de la comprometida, se acredita en la factura la parte proporcional del tiempo sin servicio.

<div id="tab:sla">

| **Compromiso**                          | **Planes Hogar** | **Plan PyME** |
|:----------------------------------------|-----------------:|--------------:|
| Instalación desde la firma del contrato |     72 h hábiles |  48 h hábiles |
| Disponibilidad mensual del servicio     |            99.5% |         99.8% |
| Registro del reclamo (ticket)           |           15 min |        15 min |
| Reparación de falla individual          |             24 h |           4 h |
| Reparación de falla de sector           |             12 h |           8 h |
| Reparación de falla masiva              |              8 h |           8 h |

Niveles de servicio comprometidos con los clientes.

</div>

## Indicadores de Gestión (KPI)

La Tabla ⟦ref:tab:kpi⟧ define los indicadores que se revisan en la reunión mensual de gestión, con su meta y el cargo responsable de cumplirla.

<div id="tab:kpi">

| **Indicador** | **Meta** | **Frecuencia** |  **Responsable** |
|:---|---:|:---|:---|
| Disponibilidad de la red | $`\geq`$ 99.5% | Mensual |  Jefe Técnico |
| Tiempo medio de reparación de fallas individuales | $`\leq`$ 12 h | Mensual |  Jefe Técnico |
| Instalaciones realizadas en 72 h o menos | $`\geq`$ 90% | Mensual |  Jefe Técnico |
| Instalaciones aceptadas en la primera visita (potencia dentro de 2 dB) | $`\geq`$ 95% | Mensual |  Jefe Técnico |
| Utilización del enlace de tránsito en la hora pico | $`\leq`$ 70% | Semanal |  Técnico de NOC |
| Reclamos por cada 100 clientes | $`\leq`$ 3 por mes | Mensual |  Coordinador Comercial |
| Reclamos resueltos en el primer contacto | $`\geq`$ 70% | Mensual |  Coordinador Comercial |
| Tasa de bajas (churn) | $`\leq`$ 1.5% mensual | Mensual |  Coordinador Comercial |
| Cumplimiento de la meta de altas (Tabla ⟦ref:tab:captacion⟧) | $`\geq`$ 100% | Trimestral |  Coordinador Comercial |
| Satisfacción del cliente (encuesta posterior a la atención) | $`\geq`$ 80% | Trimestral |  Coordinador Comercial |
| Cartera vencida a más de 30 días | $`\leq`$ 5% | Mensual |  Asistente Administrativo |

Indicadores de gestión de la operación.

</div>

# Análisis de Rentabilidad

La rentabilidad se evaluó con el flujo de caja libre del proyecto a 10 años de operación, en USD sin IVA, con el VAN, la TIR y el periodo de recuperación descontado. El cálculo está en el libro `Rentabilidad_``FTTH.xlsx`, que acompaña al informe, con una hoja por escenario, fórmulas a la vista y los supuestos editables resaltados.

## Supuestos

- **Tasa de descuento:** 12% anual, adoptada como rendimiento mínimo exigido por los socios. La TIR permite comparar el resultado con cualquier otra tasa, por ejemplo la de un crédito.

- **Ingresos:** los clientes de la Tabla ⟦ref:tab:captacion⟧ en los años 1 a 3 y de la Tabla ⟦ref:tab:demanda⟧ en los años 4 y 5, con un ingreso medio de 19.89 USD sin IVA al mes (Tabla ⟦ref:tab:planes⟧) sobre los clientes promedio de cada año.

- **Inversión:** la fase 1 del presupuesto en el año 0 y la fase 2 en el año 1, ambas con su 5% de contingencia (Sección ⟦ref:sec:presupuesto⟧). Se suman los gastos preoperativos (constitución, trámites y 3 meses de nómina antes del lanzamiento) y una ampliación en el año 4 (tercera OLT, 11 puertos PON y 85 splitters 1:4 adicionales para pasar de 960 a 1,300 clientes, 16,000 USD). Las dos primeras OLT están en el presupuesto de construcción.

- **Altas de clientes:** 129.96 USD por cada cliente nuevo y por cada reposición de un cliente perdido, con un abandono del 1.5% mensual.

- **Personal:** la dotación del organigrama de la Sección ⟦ref:sec:organigrama⟧ (Tabla ⟦ref:tab:personal⟧), con un factor de 1.35 sobre el sueldo por aportes al IESS, décimos, vacaciones y fondos de reserva.

- **Tránsito IP:** la capacidad de la Tabla ⟦ref:tab:wan⟧ (5, 7.5 y 10 Gbps, y 10 Mbps por cliente desde el año 4) a 0.40 USD por Mbps al mes. Es un valor a cotizar. Los precios en Ecuador son de los más altos de la región ⟦cite:bm_economia_digital⟧, aunque bajan cada año en los mercados competitivos ⟦cite:telegeography_transit⟧.

- **Arriendo de postes:** 8.83 USD por poste al año, la tarifa máxima regulada por ARCOTEL ⟦cite:arcotel_postes⟧ (el valor final lo fija el contrato con CENTROSUR), sobre 559 postes en el año 1 y 1,126 desde el año 2.

- **Otros gastos:** 2,150 USD al mes en gastos fijos (local y bodega, energía, vehículo, contador, asesoría legal, software comercial y telefonía), 6% de los ingresos en gastos variables (publicidad, comisiones de cobro y contribuciones regulatorias) y 2% de la inversión en red al año para mantenimiento de la planta externa.

- **Impuestos:** 15% de participación de trabajadores y 25% de impuesto a la renta sobre la utilidad, con amortización de pérdidas de años anteriores.

- **Depreciación y valor residual:** depreciación lineal a 10 años. Al final del horizonte se recupera el valor en libros de la inversión, porque la planta de fibra sigue en servicio.

<div id="tab:personal">

<table>
<caption>Dotación y nómina del plan actual (organigrama de la Sección ⟦ref:sec:organigrama⟧) y del plan ajustado. Sueldos referenciales, a contrastar con las tablas sectoriales del Ministerio del Trabajo.</caption>
<tbody>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: right;"></td>
<td colspan="2" style="text-align: center;"><strong>Plan actual</strong></td>
<td colspan="2" style="text-align: center;"><strong>Plan ajustado</strong></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Cargo</strong></td>
<td style="text-align: right;"><strong>Sueldo (USD/mes)</strong></td>
<td style="text-align: right;"><strong>Año 1</strong></td>
<td style="text-align: right;"><strong>Año 3</strong></td>
<td style="text-align: right;"><strong>Año 1</strong></td>
<td style="text-align: right;"><strong>Año 3</strong></td>
</tr>
<tr>
<td style="text-align: left;">Gerente General</td>
<td style="text-align: right;">1,200</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">1</td>
</tr>
<tr>
<td style="text-align: left;">Jefe Técnico</td>
<td style="text-align: right;">1,000</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">1</td>
</tr>
<tr>
<td style="text-align: left;">Coordinador Comercial</td>
<td style="text-align: right;">800</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">0</td>
<td style="text-align: right;">0</td>
</tr>
<tr>
<td style="text-align: left;">Asistente Administrativo-Contable</td>
<td style="text-align: right;">600</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">1</td>
</tr>
<tr>
<td style="text-align: left;">Operador NOC</td>
<td style="text-align: right;">700</td>
<td style="text-align: right;">0</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">0</td>
<td style="text-align: right;">1</td>
</tr>
<tr>
<td style="text-align: left;">Técnico instalador</td>
<td style="text-align: right;">550</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">2</td>
</tr>
<tr>
<td style="text-align: left;">Ejecutivo de ventas</td>
<td style="text-align: right;">500</td>
<td style="text-align: right;">0</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">0</td>
<td style="text-align: right;">1</td>
</tr>
<tr>
<td style="text-align: left;">Agente de atención al cliente</td>
<td style="text-align: right;">482</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Total de personas</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">7</td>
<td style="text-align: right;">12</td>
<td style="text-align: right;">6</td>
<td style="text-align: right;">8</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Nómina mensual con cargas (USD)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">6,996</td>
<td style="text-align: right;">10,751</td>
<td style="text-align: right;">5,916</td>
<td style="text-align: right;">7,536</td>
</tr>
</tbody>
</table>

</div>

## Resultados del Plan Actual

La Tabla ⟦ref:tab:flujo_base⟧ presenta el flujo de caja del plan descrito en este informe. El resultado es negativo: el VAN es de $`-447,728`$ USD, la TIR es negativa ($`-7.9\%`$) y la inversión no se recupera en 10 años. El objetivo SMART de VAN $`> 0`$ del Acta de Constitución no se cumple.

<div id="tab:flujo_base">

| **Año** | **Clientes** | **Ingresos** | **Gastos de op.** | **EBITDA** | **Impuestos** | **Inversión** | **Flujo neto** | **Acum. desc.** |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 | 128,254 | $`-`$<!-- -->128,254 | $`-`$<!-- -->128,254 |
| 1 | 250 | 29,835 | 144,323 | $`-`$<!-- -->114,488 | 0 | 133,208 | $`-`$<!-- -->247,696 | $`-`$<!-- -->349,412 |
| 2 | 600 | 101,439 | 193,976 | $`-`$<!-- -->92,537 | 0 | 55,428 | $`-`$<!-- -->147,965 | $`-`$<!-- -->467,368 |
| 3 | 960 | 186,170 | 227,778 | $`-`$<!-- -->41,608 | 0 | 65,032 | $`-`$<!-- -->106,640 | $`-`$<!-- -->543,273 |
| 4 | 1,150 | 251,807 | 238,917 | 12,891 | 0 | 65,372 | $`-`$<!-- -->52,481 | $`-`$<!-- -->576,625 |
| 5 | 1,300 | 292,383 | 248,551 | 43,832 | 0 | 48,150 | $`-`$<!-- -->4,318 | $`-`$<!-- -->579,076 |
| 6 | 1,300 | 310,284 | 249,625 | 60,659 | 0 | 30,411 | 30,248 | $`-`$<!-- -->563,751 |
| 7 | 1,300 | 310,284 | 249,625 | 60,659 | 0 | 30,411 | 30,248 | $`-`$<!-- -->550,068 |
| 8 | 1,300 | 310,284 | 249,625 | 60,659 | 0 | 30,411 | 30,248 | $`-`$<!-- -->537,851 |
| 9 | 1,300 | 310,284 | 249,625 | 60,659 | 0 | 30,411 | 30,248 | $`-`$<!-- -->526,944 |
| 10 | 1,300 | 310,284 | 249,625 | 60,659 | 0 | $`-`$<!-- -->185,372 | 246,031 | $`-`$<!-- -->447,728 |

Flujo de caja del plan actual (USD sin IVA). La inversión del año 10 es negativa porque incluye el valor residual de la red. La última columna es el flujo descontado al 12% y acumulado.

</div>

Las causas están en los gastos de operación. Con 1,300 clientes, los ingresos son de unos 310,000 USD al año, pero la nómina de 12 personas consume el 42% y el tránsito IP el 20%. El margen EBITDA queda en un 20%, cuando un ISP de fibra en operación suele superar el 40%. Por cliente, el plan actual tiene una persona cada 108 clientes. El costo de construir la red, en cambio, no es el problema: equivale a unos 25 USD por vivienda pasada.

## Plan Ajustado

Se construyó un segundo escenario con seis cambios, todos al alcance de la empresa:

1.  **Personal:** 6 personas en el año 1 y 8 en el año 3 (Tabla ⟦ref:tab:personal⟧). El Gerente General asume la coordinación comercial y el ejecutivo de ventas entra en el año 2. El Jefe Técnico supervisa la red hasta que en el año 3 se contrata el operador del NOC. Se mantienen los dos técnicos instaladores, con apoyo del contratista en los picos. Cada nueva contratación se activa al llegar a un umbral de clientes.

2.  **Tránsito IP:** contratar 10 Mbps por cliente desde el año 1, en lugar de los mínimos de la Tabla ⟦ref:tab:wan⟧, a 0.30 USD por Mbps al mes, con un contrato de 3 años.

3.  **Ingreso medio de 21 USD:** una mezcla de planes de 55%, 33% y 12% da 20.85 USD. Los servicios adicionales (IP fija, cambio de domicilio, reconexión) cubren el resto.

4.  **Clientes:** 1,600 clientes en el año 7, una penetración del 21%. Como la red construida atiende a 960, se amplía con 160 splitters 1:4 y 21 puertos PON adicionales en dos etapas: 19,000 USD en el año 4 y 11,000 USD en el año 6, cada una con una OLT más (Sección ⟦ref:sec:nap⟧).

5.  **ONT en comodato:** se recuperan en las bajas, de modo que reponer un cliente perdido cuesta la mitad de un alta nueva.

6.  **Gastos fijos:** se bajan a 1,800 USD al mes, con un local más pequeño y el vehículo compartido con el contratista.

<div id="tab:flujo_ajustado">

| **Año** | **Clientes** | **Ingresos** | **Gastos de op.** | **EBITDA** | **Impuestos** | **Inversión** | **Flujo neto** | **Acum. desc.** |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 | 125,014 | $`-`$<!-- -->125,014 | $`-`$<!-- -->125,014 |
| 1 | 250 | 31,500 | 112,263 | $`-`$<!-- -->80,763 | 0 | 131,746 | $`-`$<!-- -->212,509 | $`-`$<!-- -->314,754 |
| 2 | 600 | 107,100 | 142,506 | $`-`$<!-- -->35,406 | 0 | 50,457 | $`-`$<!-- -->85,863 | $`-`$<!-- -->383,204 |
| 3 | 960 | 196,560 | 172,173 | 24,387 | 0 | 55,909 | $`-`$<!-- -->31,522 | $`-`$<!-- -->405,641 |
| 4 | 1,200 | 272,160 | 185,349 | 86,811 | 0 | 62,823 | 23,988 | $`-`$<!-- -->390,396 |
| 5 | 1,400 | 327,600 | 195,876 | 131,724 | 0 | 41,197 | 90,527 | $`-`$<!-- -->339,028 |
| 6 | 1,500 | 365,400 | 201,744 | 163,656 | 34,759 | 40,956 | 87,941 | $`-`$<!-- -->294,474 |
| 7 | 1,600 | 390,600 | 206,856 | 183,744 | 48,189 | 31,125 | 104,430 | $`-`$<!-- -->247,236 |
| 8 | 1,600 | 403,200 | 207,612 | 195,588 | 51,354 | 18,714 | 125,520 | $`-`$<!-- -->196,540 |
| 9 | 1,600 | 403,200 | 207,612 | 195,588 | 50,675 | 18,714 | 126,199 | $`-`$<!-- -->151,032 |
| 10 | 1,600 | 403,200 | 207,612 | 195,588 | 49,997 | $`-`$<!-- -->163,942 | 309,533 | $`-`$<!-- -->51,370 |

Flujo de caja del plan ajustado (USD sin IVA), con las mismas convenciones de la Tabla ⟦ref:tab:flujo_base⟧.

</div>

<div id="tab:escenarios">

| **Escenario** | **VAN al 12% (USD)** | **TIR** | **Recuperación** | **Margen EBITDA año 10** | **ARPU de equilibrio** |
|:---|---:|---:|:---|---:|---:|
| Plan actual | $`-`$<!-- -->447,728 | $`-`$<!-- -->7.9% | más de 10 años | 20% | 30.05 |
| Plan ajustado | $`-`$<!-- -->51,370 | 9.8% | más de 10 años | 49% | 22.22 |

Indicadores de rentabilidad. El ARPU de equilibrio es el ingreso medio mensual por cliente, sin IVA, con el que el VAN es cero.

</div>

<figure id="fig:flujo" data-latex-placement="htbp">
<img src="Imgs/Flujo_Caja.png" style="width:85.0%" />
<figcaption>Flujo de caja descontado acumulado de los dos escenarios.</figcaption>
</figure>

El plan ajustado mejora el VAN en unos 396,000 USD y lleva el margen EBITDA al 49% (Tabla ⟦ref:tab:escenarios⟧ y Figura ⟦ref:fig:flujo⟧). Su TIR es del 9.8%, todavía menor que la tasa del 12%, de modo que el plan ajustado por sí solo tampoco cumple el objetivo de VAN $`> 0`$. Es rentable si se financia a un costo menor que 9.8%, o si el ingreso medio llega a 22.22 USD, un 12% más que el plan actual y todavía menos que el plan Ideal de ETAPA (Tabla ⟦ref:tab:competencia⟧).

## Análisis de Sensibilidad

La Tabla ⟦ref:tab:sensibilidad⟧ muestra el VAN cuando cada variable cambia un 20% hacia arriba o hacia abajo, con las demás fijas.

<div id="tab:sensibilidad">

<table>
<caption>Sensibilidad del VAN al 12% (USD) a cambios de <span class="math inline">±</span>20% en cada variable.</caption>
<tbody>
<tr>
<td style="text-align: left;"></td>
<td colspan="2" style="text-align: center;"><strong>Plan actual</strong></td>
<td colspan="2" style="text-align: center;"><strong>Plan ajustado</strong></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Variable</strong></td>
<td style="text-align: right;"><strong><span class="math inline">−</span>20%</strong></td>
<td style="text-align: right;"><strong>+20%</strong></td>
<td style="text-align: right;"><strong><span class="math inline">−</span>20%</strong></td>
<td style="text-align: right;"><strong>+20%</strong></td>
</tr>
<tr>
<td style="text-align: left;">ARPU</td>
<td style="text-align: right;"><span class="math inline">−</span>673,445</td>
<td style="text-align: right;"><span class="math inline">−</span>238,884</td>
<td style="text-align: right;"><span class="math inline">−</span>234,913</td>
<td style="text-align: right;">123,812</td>
</tr>
<tr>
<td style="text-align: left;">Clientes</td>
<td style="text-align: right;"><span class="math inline">−</span>598,074</td>
<td style="text-align: right;"><span class="math inline">−</span>302,576</td>
<td style="text-align: right;"><span class="math inline">−</span>175,707</td>
<td style="text-align: right;">68,339</td>
</tr>
<tr>
<td style="text-align: left;">Nómina</td>
<td style="text-align: right;"><span class="math inline">−</span>312,647</td>
<td style="text-align: right;"><span class="math inline">−</span>582,810</td>
<td style="text-align: right;">15,258</td>
<td style="text-align: right;"><span class="math inline">−</span>119,519</td>
</tr>
<tr>
<td style="text-align: left;">Precio del tránsito IP</td>
<td style="text-align: right;"><span class="math inline">−</span>391,245</td>
<td style="text-align: right;"><span class="math inline">−</span>504,212</td>
<td style="text-align: right;"><span class="math inline">−</span>21,467</td>
<td style="text-align: right;"><span class="math inline">−</span>81,509</td>
</tr>
<tr>
<td style="text-align: left;">Inversión en red</td>
<td style="text-align: right;"><span class="math inline">−</span>405,692</td>
<td style="text-align: right;"><span class="math inline">−</span>489,765</td>
<td style="text-align: right;"><span class="math inline">−</span>16,983</td>
<td style="text-align: right;"><span class="math inline">−</span>85,781</td>
</tr>
</tbody>
</table>

</div>

- El ingreso medio y el número de clientes son las variables que más pesan. En el plan ajustado, un 20% más en el ingreso medio da un VAN de 123,812 USD, y un 20% más de clientes, 68,339 USD. Por eso la encuesta de la Sección ⟦ref:sec:encuesta⟧ es el paso más importante antes de invertir.

- La nómina es la tercera variable. En el plan ajustado, bajarla un 20% basta para que el VAN sea positivo.

- La inversión en red y el precio del tránsito pesan menos. Un error del 20% en el presupuesto de la Sección ⟦ref:sec:presupuesto⟧ cambia el VAN en unos 34,000 USD.

- Ninguna variable por sí sola hace rentable el plan actual. Para eso se necesitan los cambios combinados del plan ajustado.

## Recomendación

Con los supuestos actuales no se recomienda invertir según el plan descrito en el informe. La inversión se justifica si se cumplen tres condiciones:

1.  adoptar la dotación del plan ajustado, con contrataciones atadas a umbrales de clientes;

2.  confirmar con la encuesta que la mezcla de planes permite un ingreso medio de al menos 22.3 USD, o conseguir financiamiento a menos del 9.8%;

3.  cotizar el tránsito IP a 0.30 USD por Mbps o menos.

Si la encuesta muestra una disposición a pagar menor, conviene reducir la primera fase a los sectores con mayor intención de compra y diferir la construcción del resto hasta tener clientes en lista de espera.

# Conclusiones y Recomendaciones

- La aplicación de la metodología del PMI mediante la definición de la EDT y los 10 planes subsidiarios proporciona una estructura directiva robusta. Esto garantiza que las líneas base de alcance, cronograma (16 semanas) y costos se mantengan trazables e integradas a lo largo de toda la consultoría.

- El análisis geoespacial demostró que la zona inicial entre las avenidas Max Uhle, González Suárez, Rayoloma y Pumapungo (unas 1,460 viviendas) es insuficiente para la meta de 1,000 clientes, pues exigiría una penetración cercana al 70%. La zona ampliada, un radio de 1 km alrededor del Nodo PoP limitado por la Circunvalación Sur, contiene unas 7,600 viviendas y permite alcanzar la meta con una penetración realista del 13%.

- El uso de huellas de edificaciones derivadas de imágenes satelitales y la detección automática de la postería de CENTROSUR permitieron obtener capas georreferenciadas de domicilios y postes, que constituyen la base para ubicar las cajas NAP y trazar la red de distribución en la siguiente fase.

- El análisis de dimensionamiento demuestra que iniciar con 250 abonados (8 puertos PON) y una arquitectura XGS-PON con splitters 1:32 (doble nivel 1:8 + 1:4) optimiza el uso de la infraestructura física y escala de forma ordenada hasta los 32 puertos PON con los que la red atiende a 960 clientes, la cifra real de la meta de unos 1,000, con un enlace de tránsito IP de 10 Gbps.

- El trazado poste a poste conecta las 240 cajas NAP y las 32 mufas con 10.8 km de troncal y 29.1 km de distribución sobre 1,126 postes de CENTROSUR. Cumple siete de los ocho objetivos de diseño, con un peor caso de presupuesto óptico de 24.5 dB. Quedan 16 observaciones de obra para la inspección de campo (Sección ⟦ref:sec:observaciones⟧), entre ellas 7 postes intermedios y 2 cruces por puente; el permiso del puente Santa Lucía es el más urgente, porque de él depende la troncal hacia el sur.

- Construir 16 de los 32 sectores antes del lanzamiento y los restantes durante el primer año de operación reduce a la mitad la inversión inicial en planta externa y OLT (unos 93,000 USD frente a 186,000 USD del despliegue total) sin comprometer la meta de 250 clientes, que requiere una penetración del 6.6% en la zona servida, mientras que limitarse a 8 sectores exigiría un 13% en el primer año.

- Con los supuestos actuales el plan no es rentable (VAN de $`-447,728`$ USD al 12%), porque la nómina y el tránsito IP consumen más del 60% de los ingresos. Un plan ajustado con 8 personas, tránsito contratado por demanda, un ingreso medio de 21 USD y 1,600 clientes alcanza una TIR del 9.8% y un VAN de $`-51,370`$ USD, y solo llega al equilibrio con un ingreso medio de 22.22 USD. El ingreso medio y la penetración son las variables decisivas, por lo que la encuesta de demanda debe aplicarse antes de invertir.

- La planta externa es aérea, usa postes existentes y solo requiere 7 postes nuevos, por lo que sus impactos ambientales son bajos y temporales. Los más importantes, el riesgo en el tránsito durante el tendido y los residuos electrónicos, tienen medidas concretas en el Plan de Manejo Ambiental.

- El presupuesto referencial de construcción, calculado con 18 análisis de precios unitarios sobre las cantidades del trazado, es de 192,440 USD sin IVA, repartidos en partes casi iguales entre las dos fases. Los vanos urbanos cortos hacen que los herrajes y accesorios pesen más que el propio cable, y la mayoría de los precios de materiales debe confirmarse con cotizaciones.

- La ubicación optimizada de las cajas NAP sobre la red vial mostró que 128 cajas de 8 puertos (Opción A) dejan al 10% de las viviendas a más de 150 m de su caja. Por ello se adoptó la Opción B: 240 cajas con splitter 1:4, una acometida mediana de 71 m y solo el 0.9% de las viviendas por encima del límite, sin cambiar el número de puertos PON ni el presupuesto óptico.

- El análisis temprano de los riesgos normativos, en especial la propuesta de ordenanza de CENTROSUR sobre el cableado aéreo y el soterramiento en Cuenca, todavía no aprobada, permite anticipar desde la Fase 1 una estrategia de diseño flexible, mitigando futuros impactos en el despliegue y topología de la red del ISP.

- El análisis de la ruta crítica muestra que el lanzamiento comercial es posible en la semana 22, unos cinco meses después de aprobado el proyecto. Las actividades que fijan esa fecha son el permiso del GAD, que incluye el cruce por el puente Santa Lucía, y el suministro de los materiales pasivos; el Registro SAI ante ARCOTEL tiene 3 semanas de holgura. Los 32 sectores quedan en servicio en la semana 68, antes del segundo año de operación.

- La operación requiere 7 personas en el año 1 y 12 en el año 3, organizadas en áreas técnica, comercial y administrativa, con contabilidad, asesoría legal y construcción de planta externa contratadas como servicios externos.

- El mercado de Cuenca ya ofrece fibra de 350 a 850 Mbps por unos 15 USD mensuales, por lo que el proyecto compite con un precio de entrada igual al del mercado, un precio garantizado durante 24 meses y un plan PyME con IP fija y reparación en 4 horas. El ingreso medio resultante, unos 19.90 USD mensuales por cliente, se usará en el análisis de rentabilidad.

- El plan de operación fija niveles de servicio (instalación en 72 horas, disponibilidad del 99.5%) e indicadores con un responsable en el organigrama. El enlace de tránsito, de 5 a 10 Gbps, asegura al menos 10 Mbps por cliente en la hora pico, unas tres veces el consumo medio medido.

# Referencias Normativas y Bibliográficas

- ⟦bib:pmbok⟧ Project Management Institute (PMI). *Guía de los Fundamentos para la Dirección de Proyectos (Guía del PMBOK)*.

- ⟦bib:arcotel_aereas⟧ Agencia de Regulación y Control de las Telecomunicaciones (ARCOTEL). *Norma técnica para el despliegue, ordenamiento y mantenimiento de redes físicas aéreas (Resolución ARCOTEL-2026-0086)*.

- ⟦bib:mintel_soterramiento⟧ Ministerio de Telecomunicaciones (MINTEL). *Plan Nacional de Soterramiento y Ordenamiento 2024-2025 (Acuerdo MINTEL-2024-0020)*.

- ⟦bib:ley_telecomunicaciones⟧ Asamblea Nacional del Ecuador. *Ley Orgánica Reformatoria a la Ley Orgánica de Telecomunicaciones (R.O. 59, 13-jun-2025)*.

- ⟦bib:ley_datos⟧ Asamblea Nacional del Ecuador. *Ley Orgánica de Protección de Datos Personales (2021)*.

- ⟦bib:codigo_ambiente⟧ Asamblea Nacional del Ecuador. *Código Orgánico del Ambiente y su Reglamento*.

- ⟦bib:osm⟧ OpenStreetMap contributors. *OpenStreetMap*. Disponible en: <https://www.openstreetmap.org>.

- ⟦bib:msbuildings⟧ Microsoft. *Global ML Building Footprints*. Disponible en: <https://github.com/microsoft/GlobalMLBuildingFootprints>.

- ⟦bib:mercurio_ordenanza⟧ Diario El Mercurio. *5 claves de la propuesta de Centro Sur para regular el cableado aéreo en Cuenca* (14-jul-2026). Disponible en: <https://elmercurio.com.ec/cuenca/2026/07/14/centro-sur-ordenanza-regular-cableado-aereo-cuenca/>.

- ⟦bib:etapa_planes⟧ ETAPA EP. *Planes de internet*. Disponible en: <https://www.etapa.net.ec/telecomunicaciones/internet/planes/otros-planes-de-internet/> (consultado el 10 de diciembre de 2026).

- ⟦bib:netlife_planes⟧ Netlife. *Planes de internet: fibra óptica*. Disponible en: <https://netlife.ec/planes-hogar/> (consultado el 10 de diciembre de 2026).

- ⟦bib:xtrim_planes⟧ Xtrim. *Planes de internet*. Disponible en: <https://www.xtrim.com.ec/internet> (consultado el 10 de diciembre de 2026).

- ⟦bib:openvault⟧ OpenVault. *OpenVault Broadband Insights Report, 1Q25*. 2025. Disponible en: <https://openvault.com/wp-content/uploads/2025/05/OVBI_1Q25.pdf>.

- ⟦bib:centrosur_geo⟧ Empresa Eléctrica Regional Centro Sur C.A. (CENTROSUR). *Geoportal - Servicio de Redes de Distribución (capa Poste)*. Disponible en: <https://geoportal.centrosur.gob.ec>.

- ⟦bib:arcotel_postes⟧ Agencia de Regulación y Control de las Telecomunicaciones (ARCOTEL). *Resolución Nro. ARCOTEL-2024-0253*. 2024. Disponible en: <https://www.arcotel.gob.ec/wp-content/uploads/2024/12/ARCOTEL-2024-0253.pdf>.

- ⟦bib:bm_economia_digital⟧ Banco Mundial. *Economía Digital para América Latina y el Caribe*. Disponible en: <https://documents1.worldbank.org/curated/en/099028101262416449/pdf/IDU1814d30001e2a814b741bbf711771cfdc3a0b.pdf>.

- ⟦bib:telegeography_transit⟧ TeleGeography. *IP Transit Pricing in 2026: More Competition, More Price Erosion*. 2026. Disponible en: <https://resources.telegeography.com/ip-transit-price-erosion-significant-regional-differences-remain>.

- ⟦bib:tiktok_ecuador⟧ Diario El Mercurio, con datos de Mentinno. *Usuarios de TikTok en Ecuador*. 2025. Disponible en: <https://elmercurio.com.ec/?p=1198486>.

- ⟦bib:iptv_costos⟧ S. Kerstens. *White-Label IPTV for ISPs: Total Cost of Ownership Breakdown*. Disponible en: <https://dev.to/sander_kerstens_0582734f2/white-label-iptv-for-isps-total-cost-of-ownership-breakdown-4589> (consultado el 25 de diciembre de 2026).

- ⟦bib:zapping_precio⟧ Primicias. *Zapping: transmisión de la LigaPro 2025 y nuevo plan Plus*. 2025. Disponible en: <https://www.primicias.ec/deportes/zapping-transmision-partidos-ligapro2025-nuevo-plan-plus-98827/>.

- ⟦bib:mikrotik_mpls⟧ MikroTik. *RouterOS: MPLS Overview*. Disponible en: <https://help.mikrotik.com/docs/display/ROS/Mpls+Overview> (consultado el 25 de diciembre de 2026).

- ⟦bib:vsol_olt⟧ V-SOL. *16 Port 10G Combo PON OLT V3600G2-R*. Disponible en: <https://www.vsolcn.com/product/16-port-10g-combo-pon-olt-v3600g2-r> (consultado el 25 de diciembre de 2026).

- ⟦bib:vsol_ont⟧ V-SOL. *10G PON HGU ONT with 2.5GE Port and Wi-Fi 6, HG3110AX*. Disponible en: <https://www.vsolcn.com/product/xgspon-25ge-3ge-1pots-usb30-wifi6-hgu-ont-hg3110ax> (consultado el 25 de diciembre de 2026).

- ⟦bib:ccr2116⟧ MikroTik. *CCR2116-12G-4S+*. Disponible en: <https://mikrotik.com/product/ccr2116_12g_4splus> (consultado el 25 de diciembre de 2026).

- ⟦bib:dell_r360⟧ Dell. *PowerEdge R360 Rack Server*. Disponible en: <https://www.dell.com/en-us/shop/ipovw/poweredge-r360> (consultado el 25 de diciembre de 2026).

- ⟦bib:apc_srv⟧ Schneider Electric. *APC Easy UPS SRV RM 3000VA 120V, SRV3KRA*. Disponible en: <https://www.se.com/pe/es/product/SRV3KRA/apc-easy-ups-srv-rm-3000va-120v> (consultado el 25 de diciembre de 2026).

- ⟦bib:fdp420⟧ Syscom. *Caja de distribución FiberHome FDP-420E-8*. Disponible en: <https://syscom.mx/products/177347> (consultado el 25 de diciembre de 2026).

- ⟦bib:lpscv48⟧ Syscom. *Cierre de empalme LinkedPRO LP-SCV-48*. Disponible en: <https://www.syscom.mx/producto/LP-SCV-48-LINKEDPRO-BY-EPCOM-227653.html> (consultado el 25 de diciembre de 2026).

- ⟦bib:corning_adss⟧ Corning. *ADSS Aramid Single Jacket Cable up to 100 m span*. Disponible en: <https://www.corning.com/catalog/coc/documents/product-family-specifications/pfss/a/es-ES/adss-aramid-single-jacket-cable-up-to-100m-span-lt-2.3_CALA_ESS.pdf> (consultado el 25 de diciembre de 2026).

# Análisis de Precios Unitarios por Rubro

Este anexo presenta los 18 APU del presupuesto, generados a partir del libro `APU_``Presupuesto_``FTTH.xlsx`. Los precios están en USD sin IVA.

<div id="tab:apu_r01">

<table>
<caption>APU del rubro R01: Tendido y tensado de cable ADSS 12 hilos (urbano, vanos de 33 m). Unidad: m.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Cable ADSS 12 hilos G.652D, vano 100 m</td>
<td style="text-align: right;">m</td>
<td style="text-align: right;">1.1000</td>
<td style="text-align: right;">0.55</td>
<td style="text-align: right;">0.6050</td>
</tr>
<tr>
<td style="text-align: left;">Herraje de suspensión</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">0.0263</td>
<td style="text-align: right;">14.50</td>
<td style="text-align: right;">0.3814</td>
</tr>
<tr>
<td style="text-align: left;">Herraje de retención</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">0.0066</td>
<td style="text-align: right;">18.00</td>
<td style="text-align: right;">0.1188</td>
</tr>
<tr>
<td style="text-align: left;">Soporte de reserva (raqueta)</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">0.0020</td>
<td style="text-align: right;">35.00</td>
<td style="text-align: right;">0.0700</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>1.1751</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Técnico supervisor de redes</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.95</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.0792</td>
</tr>
<tr>
<td style="text-align: left;">Liniero / técnico instalador</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4.45</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.1424</td>
</tr>
<tr>
<td style="text-align: left;">Ayudante</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4.22</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.1350</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>0.3566</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0.0178</td>
</tr>
<tr>
<td style="text-align: left;">Camión canasta con operador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">28.00</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.4480</td>
</tr>
<tr>
<td style="text-align: left;">Kit de tendido (poleas, dinamómetro, tensor)</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.00</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.0640</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>0.5298</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>2.0616</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">25%</td>
<td style="text-align: right;">0.5154</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">0.2577</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>2.83</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r02">

<table>
<caption>APU del rubro R02: Tendido y tensado de cable ADSS 24 hilos (urbano, vanos de 33 m). Unidad: m.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Cable ADSS 24 hilos G.652D, vano 100 m</td>
<td style="text-align: right;">m</td>
<td style="text-align: right;">1.1000</td>
<td style="text-align: right;">0.80</td>
<td style="text-align: right;">0.8800</td>
</tr>
<tr>
<td style="text-align: left;">Herraje de suspensión</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">0.0263</td>
<td style="text-align: right;">14.50</td>
<td style="text-align: right;">0.3814</td>
</tr>
<tr>
<td style="text-align: left;">Herraje de retención</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">0.0066</td>
<td style="text-align: right;">18.00</td>
<td style="text-align: right;">0.1188</td>
</tr>
<tr>
<td style="text-align: left;">Soporte de reserva (raqueta)</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">0.0020</td>
<td style="text-align: right;">35.00</td>
<td style="text-align: right;">0.0700</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>1.4502</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Técnico supervisor de redes</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.95</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.0792</td>
</tr>
<tr>
<td style="text-align: left;">Liniero / técnico instalador</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4.45</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.1424</td>
</tr>
<tr>
<td style="text-align: left;">Ayudante</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4.22</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.1350</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>0.3566</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0.0178</td>
</tr>
<tr>
<td style="text-align: left;">Camión canasta con operador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">28.00</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.4480</td>
</tr>
<tr>
<td style="text-align: left;">Kit de tendido (poleas, dinamómetro, tensor)</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.00</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.0640</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>0.5298</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>2.3366</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">25%</td>
<td style="text-align: right;">0.5842</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">0.2921</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>3.21</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r03">

<table>
<caption>APU del rubro R03: Tendido y tensado de cable ADSS 48 hilos (urbano, vanos de 33 m). Unidad: m.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Cable ADSS 48 hilos G.652D, vano 100 m</td>
<td style="text-align: right;">m</td>
<td style="text-align: right;">1.1000</td>
<td style="text-align: right;">1.20</td>
<td style="text-align: right;">1.3200</td>
</tr>
<tr>
<td style="text-align: left;">Herraje de suspensión</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">0.0263</td>
<td style="text-align: right;">14.50</td>
<td style="text-align: right;">0.3814</td>
</tr>
<tr>
<td style="text-align: left;">Herraje de retención</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">0.0066</td>
<td style="text-align: right;">18.00</td>
<td style="text-align: right;">0.1188</td>
</tr>
<tr>
<td style="text-align: left;">Soporte de reserva (raqueta)</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">0.0020</td>
<td style="text-align: right;">35.00</td>
<td style="text-align: right;">0.0700</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>1.8901</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Técnico supervisor de redes</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.95</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.0792</td>
</tr>
<tr>
<td style="text-align: left;">Liniero / técnico instalador</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4.45</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.1424</td>
</tr>
<tr>
<td style="text-align: left;">Ayudante</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4.22</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.1350</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>0.3566</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0.0178</td>
</tr>
<tr>
<td style="text-align: left;">Camión canasta con operador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">28.00</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.4480</td>
</tr>
<tr>
<td style="text-align: left;">Kit de tendido (poleas, dinamómetro, tensor)</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.00</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.0640</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>0.5298</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>2.7766</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">25%</td>
<td style="text-align: right;">0.6942</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">0.3471</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>3.82</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r04">

<table>
<caption>APU del rubro R04: Tendido y tensado de cable ADSS 96 hilos (urbano, vanos de 33 m). Unidad: m.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Cable ADSS 96 hilos G.652D, vano 100 m</td>
<td style="text-align: right;">m</td>
<td style="text-align: right;">1.1000</td>
<td style="text-align: right;">2.10</td>
<td style="text-align: right;">2.3100</td>
</tr>
<tr>
<td style="text-align: left;">Herraje de suspensión</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">0.0263</td>
<td style="text-align: right;">14.50</td>
<td style="text-align: right;">0.3814</td>
</tr>
<tr>
<td style="text-align: left;">Herraje de retención</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">0.0066</td>
<td style="text-align: right;">18.00</td>
<td style="text-align: right;">0.1188</td>
</tr>
<tr>
<td style="text-align: left;">Soporte de reserva (raqueta)</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">0.0020</td>
<td style="text-align: right;">35.00</td>
<td style="text-align: right;">0.0700</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>2.8801</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Técnico supervisor de redes</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.95</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.0792</td>
</tr>
<tr>
<td style="text-align: left;">Liniero / técnico instalador</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4.45</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.1424</td>
</tr>
<tr>
<td style="text-align: left;">Ayudante</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4.22</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.1350</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>0.3566</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0.0178</td>
</tr>
<tr>
<td style="text-align: left;">Camión canasta con operador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">28.00</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.4480</td>
</tr>
<tr>
<td style="text-align: left;">Kit de tendido (poleas, dinamómetro, tensor)</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.00</td>
<td style="text-align: right;">0.0160</td>
<td style="text-align: right;">0.0640</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>0.5298</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>3.7666</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">25%</td>
<td style="text-align: right;">0.9417</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">0.4708</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>5.18</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r05">

<table>
<caption>APU del rubro R05: Instalación de mufa de sector con splitter PLC 1:8 (sin fusiones). Unidad: u.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Manga de empalme 48 fusiones con bandejas</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">60.00</td>
<td style="text-align: right;">60.0000</td>
</tr>
<tr>
<td style="text-align: left;">Splitter PLC 1:8 para mufa (sin conectores)</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">12.00</td>
<td style="text-align: right;">12.0000</td>
</tr>
<tr>
<td style="text-align: left;">Fleje, hebilla y soporte para caja o mufa</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">5.00</td>
<td style="text-align: right;">5.0000</td>
</tr>
<tr>
<td style="text-align: left;">Soporte de reserva (raqueta)</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">35.00</td>
<td style="text-align: right;">35.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>112.0000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Técnico empalmador / certificador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.95</td>
<td style="text-align: right;">4.0000</td>
<td style="text-align: right;">19.8000</td>
</tr>
<tr>
<td style="text-align: left;">Ayudante</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.22</td>
<td style="text-align: right;">4.0000</td>
<td style="text-align: right;">16.8800</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>36.6800</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">1.8340</td>
</tr>
<tr>
<td style="text-align: left;">Camión canasta con operador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">28.00</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">28.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>29.8340</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>178.5140</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">25%</td>
<td style="text-align: right;">44.6285</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">22.3143</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>245.46</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r06">

<table>
<caption>APU del rubro R06: Instalación de manga de derivación troncal (sin fusiones). Unidad: u.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Manga de empalme 48 fusiones con bandejas</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">60.00</td>
<td style="text-align: right;">60.0000</td>
</tr>
<tr>
<td style="text-align: left;">Fleje, hebilla y soporte para caja o mufa</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">5.00</td>
<td style="text-align: right;">5.0000</td>
</tr>
<tr>
<td style="text-align: left;">Soporte de reserva (raqueta)</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">35.00</td>
<td style="text-align: right;">35.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>100.0000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Técnico empalmador / certificador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.95</td>
<td style="text-align: right;">3.0000</td>
<td style="text-align: right;">14.8500</td>
</tr>
<tr>
<td style="text-align: left;">Ayudante</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.22</td>
<td style="text-align: right;">3.0000</td>
<td style="text-align: right;">12.6600</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>27.5100</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">1.3755</td>
</tr>
<tr>
<td style="text-align: left;">Camión canasta con operador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">28.00</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">28.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>29.3755</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>156.8855</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">25%</td>
<td style="text-align: right;">39.2214</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">19.6107</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>215.72</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r07">

<table>
<caption>APU del rubro R07: Suministro e instalación de caja NAP con splitter 1:4. Unidad: u.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Caja NAP 8 puertos SC/APC, IP65</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">25.00</td>
<td style="text-align: right;">25.0000</td>
</tr>
<tr>
<td style="text-align: left;">Splitter PLC 1:4 SC/APC para caja NAP</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">8.00</td>
<td style="text-align: right;">8.0000</td>
</tr>
<tr>
<td style="text-align: left;">Fleje, hebilla y soporte para caja o mufa</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">5.00</td>
<td style="text-align: right;">5.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>38.0000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Liniero / técnico instalador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.45</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">4.4500</td>
</tr>
<tr>
<td style="text-align: left;">Ayudante</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.22</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">4.2200</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>8.6700</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0.4335</td>
</tr>
<tr>
<td style="text-align: left;">Camión canasta con operador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">28.00</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">28.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>28.4335</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>75.1035</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">25%</td>
<td style="text-align: right;">18.7759</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">9.3879</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>103.27</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r08">

<table>
<caption>APU del rubro R08: Fusión de fibra óptica en mufa, manga, caja u ODF. Unidad: u (hilo).</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Protector de fusión 60 mm</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">0.10</td>
<td style="text-align: right;">0.1000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>0.1000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Técnico empalmador / certificador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.95</td>
<td style="text-align: right;">0.1500</td>
<td style="text-align: right;">0.7425</td>
</tr>
<tr>
<td style="text-align: left;">Ayudante</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.22</td>
<td style="text-align: right;">0.1500</td>
<td style="text-align: right;">0.6330</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>1.3755</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0.0688</td>
</tr>
<tr>
<td style="text-align: left;">Fusionadora de fibra (alquiler)</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">8.00</td>
<td style="text-align: right;">0.1500</td>
<td style="text-align: right;">1.2000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>1.2688</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>2.7443</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">25%</td>
<td style="text-align: right;">0.6861</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">0.3430</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>3.77</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r09">

<table>
<caption>APU del rubro R09: Certificación OTDR y de potencia por hilo. Unidad: u (hilo).</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>0.0000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Técnico empalmador / certificador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.95</td>
<td style="text-align: right;">0.2500</td>
<td style="text-align: right;">1.2375</td>
</tr>
<tr>
<td style="text-align: left;">Ayudante</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.22</td>
<td style="text-align: right;">0.2500</td>
<td style="text-align: right;">1.0550</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>2.2925</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0.1146</td>
</tr>
<tr>
<td style="text-align: left;">OTDR y medidor de potencia (alquiler)</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">10.00</td>
<td style="text-align: right;">0.2500</td>
<td style="text-align: right;">2.5000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>2.6146</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>4.9071</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">25%</td>
<td style="text-align: right;">1.2268</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">0.6134</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>6.75</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r10">

<table>
<caption>APU del rubro R10: Etiquetado de cable en poste. Unidad: u.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Etiqueta de identificación con brida (ARCOTEL)</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">0.80</td>
<td style="text-align: right;">0.8000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>0.8000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Liniero / técnico instalador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.45</td>
<td style="text-align: right;">0.0500</td>
<td style="text-align: right;">0.2225</td>
</tr>
<tr>
<td style="text-align: left;">Ayudante</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.22</td>
<td style="text-align: right;">0.0500</td>
<td style="text-align: right;">0.2110</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>0.4335</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0.0217</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>0.0217</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>1.2552</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">25%</td>
<td style="text-align: right;">0.3138</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">0.1569</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>1.73</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r11">

<table>
<caption>APU del rubro R11: Plantado de poste de hormigón 12 m (vano mayor a 50 m). Unidad: u.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Poste de hormigón 12 m, 500 kg</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">300.00</td>
<td style="text-align: right;">300.0000</td>
</tr>
<tr>
<td style="text-align: left;">Material de base y relleno para poste</td>
<td style="text-align: right;">glb</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">15.00</td>
<td style="text-align: right;">15.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>315.0000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Técnico supervisor de redes</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.95</td>
<td style="text-align: right;">2.0000</td>
<td style="text-align: right;">9.9000</td>
</tr>
<tr>
<td style="text-align: left;">Liniero / técnico instalador</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4.45</td>
<td style="text-align: right;">2.0000</td>
<td style="text-align: right;">17.8000</td>
</tr>
<tr>
<td style="text-align: left;">Ayudante</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4.22</td>
<td style="text-align: right;">2.0000</td>
<td style="text-align: right;">16.8800</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>44.5800</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">2.2290</td>
</tr>
<tr>
<td style="text-align: left;">Camión grúa con operador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">40.00</td>
<td style="text-align: right;">2.0000</td>
<td style="text-align: right;">80.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>82.2290</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>441.8090</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">25%</td>
<td style="text-align: right;">110.4523</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">55.2261</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>607.49</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r12">

<table>
<caption>APU del rubro R12: Cruce por puente en tubería metálica galvanizada. Unidad: m.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Tubería metálica galvanizada 2”</td>
<td style="text-align: right;">m</td>
<td style="text-align: right;">1.0500</td>
<td style="text-align: right;">12.00</td>
<td style="text-align: right;">12.6000</td>
</tr>
<tr>
<td style="text-align: left;">Abrazadera para tubería en estructura de puente</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">0.5000</td>
<td style="text-align: right;">3.00</td>
<td style="text-align: right;">1.5000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>14.1000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Liniero / técnico instalador</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4.45</td>
<td style="text-align: right;">0.2670</td>
<td style="text-align: right;">2.3763</td>
</tr>
<tr>
<td style="text-align: left;">Ayudante</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4.22</td>
<td style="text-align: right;">0.2670</td>
<td style="text-align: right;">2.2535</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>4.6298</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0.2315</td>
</tr>
<tr>
<td style="text-align: left;">Camión canasta con operador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">28.00</td>
<td style="text-align: right;">0.2670</td>
<td style="text-align: right;">7.4760</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>7.7075</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>26.4373</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">25%</td>
<td style="text-align: right;">6.6093</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">3.3047</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>36.35</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r13">

<table>
<caption>APU del rubro R13: Suministro e instalación de OLT XGS-PON 16 puertos. Unidad: u.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">OLT XGS-PON 16 puertos, fuentes redundantes</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">3,000.00</td>
<td style="text-align: right;">3,000.0000</td>
</tr>
<tr>
<td style="text-align: left;">Patch cords y accesorios de cabecera</td>
<td style="text-align: right;">glb</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">50.00</td>
<td style="text-align: right;">50.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>3,050.0000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Técnico integrador de equipos</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.95</td>
<td style="text-align: right;">8.0000</td>
<td style="text-align: right;">39.6000</td>
</tr>
<tr>
<td style="text-align: left;">Ayudante</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.22</td>
<td style="text-align: right;">8.0000</td>
<td style="text-align: right;">33.7600</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>73.3600</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">3.6680</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>3.6680</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>3,127.0280</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">312.7028</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0%</td>
<td style="text-align: right;">0.0000</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>3,439.73</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r14">

<table>
<caption>APU del rubro R14: Suministro e instalación de módulo óptico XGS-PON N1. Unidad: u.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Módulo óptico XGS-PON N1</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">300.00</td>
<td style="text-align: right;">300.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>300.0000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Técnico integrador de equipos</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.95</td>
<td style="text-align: right;">0.2500</td>
<td style="text-align: right;">1.2375</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>1.2375</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0.0619</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>0.0619</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>301.2994</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">30.1299</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0%</td>
<td style="text-align: right;">0.0000</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>331.43</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r15">

<table>
<caption>APU del rubro R15: Suministro y configuración de router de borde. Unidad: u.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Router de borde BGP/CGNAT, 10G</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">1,000.00</td>
<td style="text-align: right;">1,000.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>1,000.0000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Técnico integrador de equipos</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.95</td>
<td style="text-align: right;">8.0000</td>
<td style="text-align: right;">39.6000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>39.6000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">1.9800</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>1.9800</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>1,041.5800</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">104.1580</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0%</td>
<td style="text-align: right;">0.0000</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>1,145.74</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r16">

<table>
<caption>APU del rubro R16: Suministro y configuración de servidor de gestión. Unidad: u.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Servidor de gestión (RADIUS, OSS/BSS, monitoreo)</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">2,500.00</td>
<td style="text-align: right;">2,500.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>2,500.0000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Técnico integrador de equipos</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.95</td>
<td style="text-align: right;">16.0000</td>
<td style="text-align: right;">79.2000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>79.2000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">3.9600</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>3.9600</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>2,583.1600</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">258.3160</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0%</td>
<td style="text-align: right;">0.0000</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>2,841.48</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r17">

<table>
<caption>APU del rubro R17: Adecuación del Nodo PoP (rack, ODF, UPS, puesta a tierra). Unidad: glb.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Rack 42U con organizadores</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">450.00</td>
<td style="text-align: right;">450.0000</td>
</tr>
<tr>
<td style="text-align: left;">ODF 96 puertos con pigtails SC/APC</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">350.00</td>
<td style="text-align: right;">350.0000</td>
</tr>
<tr>
<td style="text-align: left;">UPS en línea 3 kVA con baterías</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">900.00</td>
<td style="text-align: right;">900.0000</td>
</tr>
<tr>
<td style="text-align: left;">Sistema de puesta a tierra del nodo</td>
<td style="text-align: right;">glb</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">300.00</td>
<td style="text-align: right;">300.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>2,000.0000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Liniero / técnico instalador</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">4.45</td>
<td style="text-align: right;">24.0000</td>
<td style="text-align: right;">213.6000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>213.6000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10.6800</td>
</tr>
<tr>
<td style="text-align: left;">Camioneta de servicio</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">10.00</td>
<td style="text-align: right;">4.0000</td>
<td style="text-align: right;">40.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>50.6800</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>2,264.2800</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">226.4280</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0%</td>
<td style="text-align: right;">0.0000</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>2,490.71</strong></td>
</tr>
</tbody>
</table>

</div>

<div id="tab:apu_r18">

<table>
<caption>APU del rubro R18: Instalación de acometida (80 m) y ONT por cliente. Unidad: u.</caption>
<thead>
<tr>
<th style="text-align: left;"><strong>A. MATERIALES</strong></th>
<th style="text-align: right;"><strong>Unidad</strong></th>
<th style="text-align: right;"><strong>Cantidad</strong></th>
<th style="text-align: right;"><strong>Precio</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Cable drop 1 hilo tipo figura 8</td>
<td style="text-align: right;">m</td>
<td style="text-align: right;">80.0000</td>
<td style="text-align: right;">0.18</td>
<td style="text-align: right;">14.4000</td>
</tr>
<tr>
<td style="text-align: left;">Gancho / tensor para acometida</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">4.0000</td>
<td style="text-align: right;">1.00</td>
<td style="text-align: right;">4.0000</td>
</tr>
<tr>
<td style="text-align: left;">Conector rápido SC/APC</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">2.0000</td>
<td style="text-align: right;">1.50</td>
<td style="text-align: right;">3.0000</td>
</tr>
<tr>
<td style="text-align: left;">Roseta óptica</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">3.00</td>
<td style="text-align: right;">3.0000</td>
</tr>
<tr>
<td style="text-align: left;">ONT XGS-PON Wi-Fi 6</td>
<td style="text-align: right;">u</td>
<td style="text-align: right;">1.0000</td>
<td style="text-align: right;">50.00</td>
<td style="text-align: right;">50.0000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal materiales (M)</em></td>
<td style="text-align: right;"><em>74.4000</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>B. MANO DE OBRA</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Liniero / técnico instalador</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.45</td>
<td style="text-align: right;">2.2900</td>
<td style="text-align: right;">10.1905</td>
</tr>
<tr>
<td style="text-align: left;">Ayudante</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">4.22</td>
<td style="text-align: right;">2.2900</td>
<td style="text-align: right;">9.6638</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal mano de obra (MO)</em></td>
<td style="text-align: right;"><em>19.8543</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>C. EQUIPOS, HERRAMIENTAS Y TRANSPORTE</strong></td>
<td style="text-align: right;"><strong>Número</strong></td>
<td style="text-align: right;"><strong>USD/h</strong></td>
<td style="text-align: right;"><strong>h/u</strong></td>
<td style="text-align: right;"><strong>Total</strong></td>
</tr>
<tr>
<td style="text-align: left;">Herramienta menor (% de MO)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5%</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0.9927</td>
</tr>
<tr>
<td style="text-align: left;">Camioneta de servicio</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">10.00</td>
<td style="text-align: right;">2.2900</td>
<td style="text-align: right;">22.9000</td>
</tr>
<tr>
<td colspan="4" style="text-align: left;"><em>Subtotal equipos (EQ)</em></td>
<td style="text-align: right;"><em>23.8927</em></td>
</tr>
<tr>
<td style="text-align: left;"><strong>COSTO DIRECTO (CD = M + MO + EQ)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>118.1470</strong></td>
</tr>
<tr>
<td style="text-align: left;">Indirectos (% del CD)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10%</td>
<td style="text-align: right;">11.8147</td>
</tr>
<tr>
<td style="text-align: left;">Utilidad (% de CD + CI)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">0%</td>
<td style="text-align: right;">0.0000</td>
</tr>
<tr>
<td style="text-align: left;"><strong>PRECIO UNITARIO (USD sin IVA)</strong></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"><strong>129.96</strong></td>
</tr>
</tbody>
</table>

</div>
