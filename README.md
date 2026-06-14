# python-circt-example

Examples and reproductions for CIRCT Python bindings.

## Running with Python 3.14t (Free-Threaded)

The CIRCT Python bindings in this environment are built for Python 3.14t. Use the following command to run scripts:

```powershell
# Set PYTHONPATH to include the CIRCT and MLIR build directories
$env:PYTHONPATH = "C:\Users\Matt\Projects\vctx\circt\build\tools\circt\python_packages\circt_core;C:\Users\Matt\Projects\vctx\circt\build\tools\mlir\python_packages\mlir_core"

# Run with Python 3.14t and GIL disabled
py -3.14t -X gil=0 run_passes.py
```

### Running Arc Passes

To run the Arc-specific optimization passes:

```powershell
# Set PYTHONPATH (if not already set)
$env:PYTHONPATH = "C:\Users\Matt\Projects\vctx\circt\build\tools\circt\python_packages\circt_core;C:\Users\Matt\Projects\vctx\circt\build\tools\mlir\python_packages\mlir_core"

# Run the Arc pass script
py -3.14t -X gil=0 run_arc_passes.py
```

## Using `circt-opt`

You can run the `arc-allocate-state` pass directly on MLIR files:

```powershell
C:\Users\Matt\Projects\vctx\circt\build\bin\circt-opt.exe --arc-allocate-state arc_repro.mlir
```

## Important Notes

### Pass Nesting
Some passes, like `arc-allocate-state`, are restricted to specific operations (e.g., `arc.model`). When using the Python `PassManager`, you must nest these passes correctly:

```python
# Correct nesting for arc-allocate-state
pm = PassManager.parse("builtin.module(arc.model(arc-allocate-state))")
```

## Contents

- `repro.mlir`: A sample HW/Comb MLIR file.
- `arc_repro.mlir`: A sample Arc dialect MLIR file.
- `run_passes.py`: Python script to run general passes (CSE, Canonicalize).
- `run_arc_passes.py`: Python script specifically for Arc dialect state allocation.
