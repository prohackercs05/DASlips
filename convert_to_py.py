import json
import os

root = '.'
for i in range(1, 31):
    folder = os.path.join(root, f'Slip_{i}')
    if not os.path.isdir(folder):
        continue
    
    nb_path = os.path.join(folder, f'Slip_{i}.ipynb')
    py_path = os.path.join(folder, f'Slip_{i}.py')
    
    if os.path.exists(nb_path):
        try:
            with open(nb_path, 'r', encoding='utf-8') as f:
                nb = json.load(f)
            
            py_code = []
            for cell in nb.get('cells', []):
                if cell['cell_type'] == 'code':
                    source = cell['source']
                    if isinstance(source, str):
                        lines = source.splitlines(True)
                    else:
                        lines = source
                    
                    for line in lines:
                        stripped = line.strip()
                        if stripped.startswith('#') or stripped.startswith('%') or stripped.startswith('!'):
                            continue
                        py_code.append(line)
                    py_code.append('\n')
            
            while py_code and py_code[-1] == '\n':
                py_code.pop()
                
            with open(py_path, 'w', encoding='utf-8') as f:
                f.writelines(py_code)
            print(f"DONE: Slip_{i}")
        except Exception as e:
            print(f"ERR: Slip_{i}: {e}")
