# Convierte main.tex en informe.md conservando referencias (⟦ref:x⟧, ⟦cite:x⟧) y la bibliografía.
# Uso: uv run --no-project --with pypandoc-binary python -I tex_a_md.py main.tex informe.md
import os, re, sys, pypandoc
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
t = re.sub(r'^\\input\{([^}]+)\}', lambda m: open(os.path.join(os.path.dirname(os.path.abspath(src)), m.group(1) + '.tex'), encoding='utf-8').read(), t, flags=re.M)  # incluye los archivos de \input
t = t.replace(r'\begin{apu}', r'\begin{table}').replace(r'\end{apu}', r'\end{table}')
t = re.sub(r'>\{\\raggedright\\arraybackslash\}X', 'X', t)
t = re.sub(r'\\mbox\{(\\textbf\{[^}]*\})\}', r'\1', t)
t = re.sub(r'^\\multicolumn\{([34])\}\{l\}\{((?:[^{}]|\{[^{}]*\})*)\} &', lambda m: m[2] + ' &' * int(m[1]), t, flags=re.M)
# dos figuras a la par (minipage con su propio pie): una figura por cada una
def separa(m):
    b = re.findall(r'\\begin\{minipage\}\[t\]\{[^}]*\}\\centering (.*?)\\end\{minipage\}', m[0], flags=re.S)
    if len(b) < 2 or not all(r'\caption' in x for x in b): return m[0]
    return '\n\n'.join('\\begin{figure}[htbp]\n%s\n\\end{figure}' % x for x in b)
t = re.sub(r'\\begin\{figure\}.*?\\end\{figure\}', separa, t, flags=re.S)
t = re.sub(r'\\(begin|end)\{multicols\}(\{2\})?|\\newgeometry\{[^}]*\}', '', t)
t = re.sub(r'\\(?:eq)?ref\{([^}]+)\}', r'⟦ref:\1⟧', t)
t = re.sub(r'\\cite\{([^}]+)\}', r'⟦cite:\1⟧', t)
t = re.sub(r'\\begin\{thebibliography\}\{[^}]*\}', r'\\begin{itemize}', t)
t = t.replace(r'\end{thebibliography}', r'\end{itemize}')
# pandoc descarta las tablas envueltas en \resizebox: se quita la envoltura
t = re.sub(r'\\resizebox\{\\textwidth\}\{!\}\{(\\begin\{tabular\}.*?\\end\{tabular\})\}', lambda m: m.group(1), t, flags=re.S)
t = re.sub(r'\\bibitem\{([^}]+)\}', r'\\item ⟦bib:\1⟧', t)
i0 = t.find('\n\\section{') + 1
body = t[i0:]
md = pypandoc.convert_text(r'\documentclass{article}\begin{document}' + body, 'gfm+tex_math_dollars',
                           format='latex+raw_tex', extra_args=['--wrap=none'])
labels = re.findall(r'\\label\{([^}]+)\}', t)
head = ('<!-- GENERADO desde main.tex con Scripts/tex_a_md.py: no editar a mano (main.tex es la fuente).\n'
        '     Marcas: ⟦ref:label⟧ = \\ref, ⟦cite:clave⟧ = \\cite, ⟦bib:clave⟧ = \\bibitem.\n'
        '     Portada, preámbulo y estilos viven solo en main.tex. Unidades: en el .tex van con \\SI{}{}.\n'
        f'     Etiquetas existentes: {", ".join(labels)} -->\n\n')
open(dst, 'w', encoding='utf-8').write(head + md)
print(len(md), 'caracteres;', len(labels), 'etiquetas')
