@echo off
setlocal enabledelayedexpansion
for /L %%i in (1,1,30) do (
    set "NB=Slip_%%i\Slip_%%i.ipynb"
    set "PY=Slip_%%i\Slip_%%i.py"
    if exist "!NB!" (
        echo Converting !NB! ...
        python -c "import json; nb=json.load(open(r'!NB!', encoding='utf-8')); code=[line for cell in nb['cells'] if cell['cell_type']=='code' for line in cell['source'] if not line.strip().startswith(('#','%%','!'))]; open(r'!PY!', 'w', encoding='utf-8').writelines(code)"
        if exist "!PY!" (
            echo SUCCESS: !PY!
        ) else (
            echo FAILED: !PY!
        )
    )
)
