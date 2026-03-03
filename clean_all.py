import json
import os

def clean_notebook(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    modified = False
    for cell in nb.get('cells', []):
        if cell['cell_type'] == 'code':
            source = cell['source']
            if isinstance(source, str):
                lines = source.splitlines(True)
            else:
                lines = source
            
            new_lines = []
            for line in lines:
                # Remove lines that are purely comments (ignoring leading/trailing whitespace)
                # This specifically targets the lines the user requested like "# 1. Create..."
                if line.strip().startswith('#'):
                    continue
                
                # Also handle trailing comments to keep it very clean
                if ' #' in line:
                    line = line.split(' #')[0].rstrip()
                    if not line.endswith('\n'):
                        line += '\n'
                
                new_lines.append(line)
            
            if new_lines != lines:
                cell['source'] = new_lines
                modified = True
                
    if modified:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(nb, f, indent=1)
        return True
    return False

root = r'C:\Users\Tanuja\Downloads\DASlips'
for i in range(1, 31):
    path = os.path.join(root, f'Slip_{i}', f'Slip_{i}.ipynb')
    if os.path.exists(path):
        try:
            if clean_notebook(path):
                print(f"Cleaned: Slip_{i}")
        except Exception as e:
            print(f"Error in Slip_{i}: {e}")
