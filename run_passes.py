import circt
from circt.ir import Context, Module
from circt.passmanager import PassManager
import sys

# 1. Create a Context and register CIRCT dialects
ctx = Context()
circt.register_dialects(ctx)

# 2. Load the MLIR module
with open("repro.mlir", "r") as f:
    mlir_input = f.read()

with ctx:
    mod = Module.parse(mlir_input)
    print("--- Original IR ---")
    print(mod)

    # 3. Create a PassManager and add passes
    # We use "cse" to remove the redundant add and "canonicalize" for general cleanup
    # We nest arc-allocate-state inside arc.model
    pm = PassManager.parse("builtin.module(cse,canonicalize,arc.model(arc-allocate-state))")

    # 4. Run the passes
    pm.run(mod.operation)

    print("\n--- Optimized IR ---")
    print(mod)

    # 5. Optional: Export to Verilog
    print("\n--- Exported Verilog ---")
    circt.export_verilog(mod, sys.stdout)
