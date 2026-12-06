"""Gera o HTML de um plano em markdown, com a identidade da marca.
Uso: python3 _gerar_html.py arquivo.md "Título da aba" "rodapé" """
import markdown, re, sys
md, titulo, rodape = sys.argv[1], sys.argv[2], sys.argv[3]
src = open(md).read()
body = markdown.markdown(src, extensions=['tables', 'fenced_code', 'sane_lists'])
body = re.sub(r'<p>(\d\d) / ', r'<p class="item"><span class="n">\1 /</span> ', body)
body = re.sub(r'\n(\d\d) / ', r'</p>\n<p class="item"><span class="n">\1 /</span> ', body)
body = body.replace('<table>', '<div class="tw"><table>').replace('</table>', '</table></div>')
toc = []
def h2(m):
    t = re.sub('<[^>]+>', '', m.group(1)); i = 's' + str(len(toc)); toc.append((i, t))
    return f'<h2 id="{i}">{m.group(1)}</h2>'
body = re.sub(r'<h2>(.*?)</h2>', h2, body)
nav = ''.join(f'<a href="#{i}">{t}</a>' for i, t in toc)
m = re.search(r'(<h1>.*?</h1>)(.*?)(<h2 id="s0">)', body, re.S)
body = body[:m.start()] + m.group(1) + m.group(2) + f'<nav aria-label="Índice">{nav}</nav>' + m.group(3) + body[m.end():]
css = '''
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{--terra:#6B4629;--pedra:#BDA78D;--preto:#0A0A0A;--off:#F5F0E8;--corpo:#b8b2a8;--linha:#242424;--caixa:#111}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{background:var(--preto);color:var(--off);font-family:'Raleway',sans-serif;font-weight:300;line-height:1.7}
.wrap{max-width:860px;margin:0 auto;padding:48px 16px 120px}
@media(min-width:700px){.wrap{padding:80px 32px 140px}}
.marca{font-family:'DM Mono',monospace;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--pedra);margin-bottom:24px}
h1{font-family:'Playfair Display',serif;font-weight:400;font-size:clamp(30px,6vw,52px);line-height:1.14;margin-bottom:24px}
h2{font-family:'Playfair Display',serif;font-weight:700;font-size:clamp(24px,4.4vw,32px);line-height:1.25;margin:72px 0 20px;padding-top:28px;border-top:1px solid var(--linha);scroll-margin-top:16px}
h3{font-family:'Playfair Display',serif;font-style:italic;font-weight:400;font-size:21px;color:var(--pedra);margin:40px 0 12px}
p{font-size:16px;color:var(--corpo);margin-bottom:14px}
strong{color:var(--off);font-weight:600}
a{color:var(--pedra)}
hr{border:0;height:0;margin:0}
ul,ol{margin:0 0 16px 20px;color:var(--corpo);font-size:16px}
li{margin-bottom:6px}
li::marker{color:var(--terra)}
p.item{padding-left:44px;position:relative}
p.item .n{position:absolute;left:0;top:2px;font-family:'DM Mono',monospace;font-size:13px;color:var(--pedra)}
.tw{overflow-x:auto;margin:16px 0 24px;border:1px solid var(--linha)}
table{border-collapse:collapse;width:100%;min-width:520px;font-size:14px}
th{font-weight:600;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--pedra);text-align:left;padding:12px 14px;border-bottom:1px solid var(--linha);background:var(--caixa)}
td{padding:11px 14px;border-bottom:1px solid var(--linha);color:var(--corpo);vertical-align:top}
tr:last-child td{border-bottom:0}
td:first-child{color:var(--off)}
blockquote{border-left:3px solid var(--terra);background:var(--caixa);padding:18px 20px;margin:12px 0 24px}
blockquote p{font-size:15px;color:#d6cfc3;margin-bottom:10px}
blockquote p:last-child{margin-bottom:0}
blockquote ol,blockquote ul{font-size:15px;color:#d6cfc3}
pre{background:var(--caixa);border:1px solid var(--linha);padding:18px;overflow-x:auto;margin:12px 0 24px}
code{font-family:'DM Mono',monospace;font-size:13px;color:#d6cfc3}
pre code{line-height:1.7}
nav{display:grid;margin:32px 0 8px;border:1px solid var(--linha)}
nav a{display:block;padding:12px 16px;text-decoration:none;color:var(--off);font-size:14px;font-weight:500;border-bottom:1px solid var(--linha)}
nav a:last-child{border-bottom:0}
nav a:hover{background:var(--caixa);color:var(--pedra)}
.topo{position:fixed;right:16px;bottom:16px;background:var(--terra);color:var(--off);text-decoration:none;font-size:11px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;padding:12px 14px}
footer{margin-top:72px;border-top:1px solid var(--linha);padding-top:20px;font-family:'DM Mono',monospace;font-size:11px;letter-spacing:.15em;text-transform:uppercase;color:#666}
@media print{body{background:#fff;color:#000}p,td,li{color:#222}.topo,nav{display:none}}
'''
html = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{titulo}</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Raleway:wght@300;400;500;600&family=DM+Mono&display=swap" rel="stylesheet">
<style>{css}</style></head><body><main class="wrap" id="topo">
<div class="marca">Quinta Essência / Essência Digital</div>
{body}
<footer>{rodape}</footer></main>
<a class="topo" href="#topo">Topo</a></body></html>'''
out = md[:-3] + '.html'
open(out, 'w').write(html)
print(out, len(html), len(toc), 'itens', html.count('class="item"'))
