#!/usr/bin/env python3
"""builds docs/ppo-sparring-report.pdf from report.html. needs google chrome."""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))

rows = subprocess.check_output(['git', 'log', '--reverse', '--format=%ad|%s', '--date=format:%b %-d'], cwd=REPO, text=True).strip().split('\n')
t = ['<table><tr><th>date</th><th>commit</th></tr>']
for r in rows:
    d, m = r.split('|', 1)
    t.append(f'<tr><td style="white-space:nowrap">{d.lower()}</td><td>{m.lower()}</td></tr>')
t.append('</table>')

html = open(os.path.join(HERE, 'report.html')).read().replace('{{COMMITS}}', ''.join(t))
built = os.path.join(HERE, '_built.html')
open(built, 'w').write(html)
out = os.path.join(REPO, 'docs', 'ppo-sparring-report.pdf')
chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
subprocess.run([chrome, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={out}', 'file://' + built], check=True, capture_output=True)
os.remove(built)
# attach the old paper at the end
tmp = out + '.tmp'
subprocess.run(['pdfunite', out, os.path.join(REPO, 'docs', 'prior', 'portfolio_paper2.pdf'), tmp], check=True)
os.replace(tmp, out)
print('wrote', out)
