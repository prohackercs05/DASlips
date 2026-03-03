import json
import os
import re

def clean_lines(lines, is_py=False):
    cleaned = []
    for line in lines:
        content = line.strip()
        # Skip if it's a comment line
        if content.startswith('#'):
            continue
        # Skip magic commands (often cause syntax errors in IDEs)
        if content.startswith('%') or content.startswith('!'):
            continue
        # Remove trailing comments
        # Handle cases like: print("hi") # comment
        # Simplified: just keep the line as is if it has content, 
        # or strip trailing # if it's not in a string (doing basic strip for now)
        if ' #' in line:
            line = line.split(' #')[0].rstrip() + ('\n' if line.endswith('\n') else '')
        
        if line.strip():
            cleaned.append(line)
    return cleaned

for i in range(1, 31):
    folder = f'Slip_{i}'
    nb_path = os.path.join(folder, f'Slip_{i}.ipynb')
    py_path = os.path.join(folder, f'Slip_{i}.py')
    
    if os.path.exists(nb_path):
        try:
            with open(nb_path, 'r', encoding='utf-8') as f:
                nb = json.load(f)
            
            for cell in nb.get('cells', []):
                if cell['cell_type'] == 'code':
                    cell['source'] = clean_lines(cell['source'])
            
            with open(nb_path, 'w', encoding='utf-8') as f:
                json.dump(nb, f, indent=1)
            print(f"Cleaned {nb_path}")
        except Exception as e:
            print(f"Error cleaning {nb_path}: {e}")

    # Re-generate .py file from the cleaned notebook to ensure consistency
    if os.path.exists(nb_path):
        try:
            with open(nb_path, 'r', encoding='utf-8') as f:
                nb = json.load(f)
            
            py_code = []
            for cell in nb.get('cells', []):
                if cell['cell_type'] == 'code':
                    lines = cell['source']
                    if lines:
                        py_code.extend(lines)
                        if not lines[-1].endswith('\n'):
                            py_code.append('\n')
                        py_code.append('\n')
            
            with open(py_path, 'w', encoding='utf-8') as f:
                f.writelines(py_code)
            print(f"Updated {py_path}")
        except Exception as e:
            print(f"Error updating {py_path}: {e}")
