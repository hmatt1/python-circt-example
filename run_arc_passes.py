import circt
from circt.ir import Context, Module
from circt.passmanager import PassManager
import sys

# 1. Create a Context and register CIRCT dialects
ctx = Context()
circt.register_dialects(ctx)

# 2. Load the MLIR module
with open("arc_repro.mlir", "r") as f:
    mlir_input = f.read()

with ctx:
    mod = Module.parse(mlir_input)
    print("--- Original Arc IR ---")
    print(mod)

    # 3. Create a PassManager and add passes
    # Using cse and canonicalize for cleanup.
    # arc-allocate-state is used to manage storage for states within arc.model.
    pm = PassManager.parse("builtin.module(cse,canonicalize,arc.model(arc-allocate-state))")

    # 4. Run the passes
    pm.run(mod.operation)

    print("\n--- Optimized Arc IR ---")
    print(mod)

    # Note: Verilog export might not be supported directly for Arc dialect 
    # as it is intended for simulation (arcilator).
