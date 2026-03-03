import json
import os
import sys

def clean_notebook(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            nb = json.load(f)
    except Exception as e:
        print(f"Failed to read {filepath}: {e}")
        return False
    
    modified = False
    for cell in nb.get('cells', []):
        if cell['cell_type'] == 'code':
            source = cell['source']
            if not source:
                continue
                
            if isinstance(source, str):
                lines = source.splitlines(True)
            else:
                lines = source
            
            new_lines = []
            for line in lines:
                # Remove lines that are purely comments (ignoring leading/trailing whitespace)
                stripped = line.strip()
                if stripped.startswith('#'):
                    modified = True
                    continue
                
                # Handle trailing comments
                if ' #' in line:
                    line = line.split(' #')[0].rstrip()
                    if not line.endswith('\n'):
                        line += '\n'
                    modified = True
                
                new_lines.append(line)
            
            if modified:
                cell['source'] = new_lines
                
    if modified:
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(nb, f, indent=1)
            return True
        except Exception as e:
            print(f"Failed to write {filepath}: {e}")
            return False
    return False

root = r'C:\Users\Tanuja\Downloads\DASlips'
for i in range(1, 31):
    folder = os.path.join(root, f'Slip_{i}')
    if not os.path.isdir(folder):
        continue
    filepath = os.path.join(folder, f'Slip_{i}.ipynb')
    if os.path.exists(filepath):
        if clean_notebook(filepath):
            print(f"SUCCESS: {filepath}")
        else:
            print(f"SKIP (No comments): {filepath}")
    else:
        print(f"NOT FOUND: {filepath}")
