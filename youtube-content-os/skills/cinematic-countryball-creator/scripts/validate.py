#!/usr/bin/env python3
import pathlib, re, json, subprocess, sys, shutil
p=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).resolve().parents[1]/'assets/template'
html=(p/'index.html').read_text(); js=(p/'scene.mjs').read_text()
m=re.search(r'<script type="module">(.*?)</script>',html,re.S)
assert m and m.group(1).strip()==js.strip(), 'HTML inline source and scene.mjs differ'
json.loads((p/'map.json').read_text())
assert shutil.which('node'), 'Node.js required for JS syntax verification'
subprocess.run(['node','--check',str(p/'scene.mjs')],check=True)
print('PASS: inline source synchronized, JavaScript syntax valid, map JSON valid. Visual WebGL test still required.')
