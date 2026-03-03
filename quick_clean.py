import json
import os

root = r'C:\Users\Tanuja\Downloads\DASlips'
for i in range(1, 31):
    fp = os.path.join(root, f'Slip_{i}', f'Slip_{i}.ipynb')
    if os.path.exists(fp):
        with open(fp, 'r', encoding='utf-8') as f:
            nb = json.load(f)
        
        for cell in nb.get('cells', []):
            if cell['cell_type'] == 'code':
                new_source = [l for l in cell['source'] if not l.strip().startswith('#')]
                cell['source'] = new_source
        
        with open(fp, 'w', encoding='utf-8') as f:
            json.dump(nb, f, indent=1)
        print(f"DONE: Slip_{i}")
