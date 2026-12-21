"""Refresh the static lessons. Requires mistune and beautifulsoup4. Never executes cells."""
from pathlib import Path
from html import escape
from bs4 import BeautifulSoup
import base64
import json
import re
import mistune

repo = Path(__file__).resolve().parents[1]
docs = repo / 'docs'
lessons = docs / 'lessons'
lessons.mkdir(exist_ok=True)
source = repo / 'social-survey-simulation'
files = {p.name.split('_')[0]: p for p in source.rglob('*.ipynb') if '.ipynb_checkpoints' not in p.parts}
order = ['01','02','03','04','05','05B','06','07','08']
markdown = mistune.create_markdown(escape=True) if hasattr(mistune,'create_markdown') else mistune.Markdown(escape=True)

def scores():
    import csv
    path = next(source.rglob('06_*三组评分.csv'))
    with path.open(encoding='utf-8-sig') as file:
        rows = list(csv.DictReader(file))
    bars = []
    for group in ('同一人 × 新题', '新人 × 旧题', '新人 × 新题'):
        bars.append(f'<strong>{group}</strong>')
        for method in ('Zero-shot','LoRA'):
            record = next(x for x in rows if x['测试类别']==group and x['方法']==method)
            rate = float(record['全组正确率'])
            bars.append(f'<div>{method}<span><i style="width:{rate:.1%}"></i></span>{rate:.1%}</div>')
    return '<div class="scores">' + ''.join(bars) + '</div>'

def render_output(output, name):
    data = output.get('data', {})
    if 'text/html' in data:
        table = BeautifulSoup(''.join(data['text/html']), 'html.parser').find('table')
        if table:
            for tag in table.find_all(True):
                if tag.name not in ['thead','tbody','tr','th','td','tfoot']:
                    tag.unwrap()
                else:
                    tag.attrs = {k:v for k,v in tag.attrs.items() if k in ('rowspan','colspan')}
            table.attrs = {}
            return str(table)
    if 'image/png' in data:
        if name == '06-12-1.png':
            return scores()
        (lessons / name).write_bytes(base64.b64decode(''.join(data['image/png'])))
        return f'<img loading="lazy" src="{name}" alt="课堂实验输出图">'
    if output.get('name') == 'stderr':
        return ''
    text = ''.join(output.get('text', data.get('text/plain', [])))
    return '<pre>'+escape(text)+'</pre>' if text.strip() else ''

def render_cells(cells, number):
    count = 0
    for cell in cells:
        text = ''.join(cell['source']).strip()
        if cell['cell_type'] == 'markdown':
            if text.startswith('下一课'):
                continue
            text = text.split('**课程顺序**')[0]
            text = text.replace('不做微调可直接进入第 6 课，比较第 4 课的方法。','可直接阅读第 06 课的评分结果。重新评分需第 02 和 05B 课的输出。')
            text = text.replace('末格可扩展到 120 条，供第 6 课评分。','末格可扩展到 120 条，用于比较提示方式。')
            yield markdown(text)
        elif cell['cell_type'] == 'code':
            count += 1
            yield f'<details><summary>查看代码 · {count:02}</summary><pre><code>{escape(text)}</code></pre></details>'
            for j, output in enumerate(cell.get('outputs', [])):
                content = render_output(output, f'{number}-{count}-{j}.png')
                if content:
                    yield '<div class="output">'+content+'</div>'

for i, n in enumerate(order):
    path = files[n]
    cells = json.loads(path.read_text())['cells']
    title = escape(cells[0]['source'][0].strip('# \n'))
    content = '\n'.join(render_cells(cells, n))
    prev = f'<a href="{order[i-1]}.html">← 上一课 {order[i-1]}</a>' if i else ''
    following = f'<a href="{order[i+1]}.html">下一课 {order[i+1]} →</a>' if i+1 < len(order) else ''
    link = 'https://github.com/PiLab-ZJU/social-ai-tutorials/blob/main/'+path.relative_to(repo).as_posix()
    (lessons / f'{n}.html').write_text(f'''<!doctype html>
<html lang="zh-CN"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{n} · {title} | Social AI Tutorials</title>
<link rel="stylesheet" href="../style.css">
</head><body>
<header><nav aria-label="课程导航">
<a class="brand" href="../index.html">Pi<em>Lab</em><span>Tutorials</span></a>
<a href="../social-survey-simulation.html#lessons">课程目录</a>
<a href="{link}">源码 ↗</a>
</nav></header>
<main><article class="lesson">
<div class="intro english">社会调查模拟　/　第 {n} 课</div>
{content}
<div class="pager">{prev}<a href="../social-survey-simulation.html#lessons">全部课程</a>{following}</div>
</article></main>
</body></html>
''')
