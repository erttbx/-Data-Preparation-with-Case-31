"""Execute the authored analysis template, then write a Markdown-only Quarto dashboard.

Run: python build_dashboard.py && quarto render
This build runs Python directly and does not require a networked Jupyter kernel.
"""
from pathlib import Path
import ast
import re
import os
import json
import html
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from IPython.display import Markdown

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
(ROOT/'figures').mkdir(exist_ok=True)
source = (ROOT/'source/dashboard-template.md').read_text()
namespace = {}
chunk_number = 0

def run_chunk(match):
    global chunk_number
    chunk_number += 1
    code = match.group(1)
    options = dict(re.findall(r'^#\| ([\w-]+):\s*(.*)$',code,re.M))
    outputs = []
    def capture_display(value):
        if isinstance(value, Markdown):
            outputs.append(value.data)
        elif hasattr(value,'to_html'):
            outputs.append('```{=html}\n'+value.to_html(border=0,classes='table table-striped',float_format=lambda x:f'{x:.1f}')+'\n```')
        else:
            outputs.append(str(value))
    def capture_show():
        name = options.get('label',f'plot-{chunk_number}')
        path = f'figures/{name}.svg'
        plt.gcf().savefig(path,bbox_inches='tight')
        plt.close()
        alt = options.get('fig-alt','Dashboard chart').strip('"')
        outputs.append(f'![{alt}]({path})')
    namespace['display'] = capture_display
    plt.show = capture_show
    statements = ast.parse(code)
    result = None
    if statements.body and isinstance(statements.body[-1],ast.Expr):
        expression = statements.body.pop()
        exec(compile(statements,'<dashboard analysis>','exec'),namespace)
        # Setup imports IPython.display; restore the capture after that import.
        namespace['display'] = capture_display
        result = eval(compile(ast.Expression(expression.value),'<dashboard value>','eval'),namespace)
    else:
        exec(compile(statements,'<dashboard analysis>','exec'),namespace)
        namespace['display'] = capture_display
    if options.get('include')=='false':
        return ''
    if options.get('content')=='valuebox':
        title = options.get('title','').strip('"')
        subtitle = result.get('subtitle','')
        title = title + (' — '+subtitle if subtitle else '')
        return f'::: {{.valuebox icon="{options.get("icon","info-circle")}" color="{options.get("color","primary")}"}}\n{title}\n\n{result["value"]}\n:::'
    return '\n\n'.join(outputs)

rendered = re.sub(r'```\{python\}\n(.*?)\n```',run_chunk,source,flags=re.S)
rendered = rendered.replace('jupyter: python3\n','')
rendered = rendered.replace('This dashboard is rendered from executable Python chunks in `dashboard.qmd`. To reproduce it, install Python dependencies from `requirements.txt` and run `quarto render` from the project folder. All charts and tables are recalculated from the included CSV.', 'The analysis template in `source/dashboard-template.md` contains executable Python. Run `python build_dashboard.py` to recalculate every chart and table from the included CSV, then run `quarto render` to generate the website. `dashboard.qmd` is the generated Markdown-only dashboard. This build executes Python directly; Quarto renders the resulting layout.')
(ROOT/'dashboard.qmd').write_text(rendered)
metrics = {'records':len(namespace['df']), 'employee':namespace['emp'].to_dict('records'), 'awareness':namespace['aw'].to_dict('records')}
(ROOT/'data/dashboard-metrics.json').write_text(json.dumps(metrics,indent=2))
print(f'Executed {chunk_number} analysis chunks; wrote dashboard.qmd, four charts, and metrics JSON.')
