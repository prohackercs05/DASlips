import json
import os

def remove_comments_from_nb(filepath):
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
                # Remove lines that are purely comments (potentially with leading whitespace)
                if line.strip().startswith('#'):
                    continue
                
                # Handle trailing comments - look for a space followed by #
                # This is a safe way to avoid hitting # inside strings like "color='#ff0000'"
                if ' #' in line:
                    # Keep everything before the space+#
                    line = line.split(' #')[0].rstrip()
                    # Add back newline if it was there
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
            if remove_comments_from_nb(path):
                print(f"Cleaned: {path}")
            else:
                print(f"No comments found in: {path}")
        except Exception as e:
            print(f"Error processing {path}: {e}")
