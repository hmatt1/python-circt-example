import circt
from circt.ir import Context, Module
from circt.passmanager import PassManager
import subprocess
import tempfile
import os

import mlir

print(dir(mlir))

## not working

#from mlir.execution_engine import ExecutionEngine

# 1. Define the MLIR code
# We use standard MLIR dialects (arith, func) and lower them to LLVM
mlir_code = """
module {
  func.func @main() -> i32 {
    %c21 = arith.constant 21 : i32
    %res = arith.addi %c21, %c21 : i32
    return %res : i32
  }
}
"""

def run_jit():
    ctx = Context()
    # Register dialects. 
    # Even though we are using standard MLIR dialects, 
    # CIRCT's register_dialects often includes them or we can rely on auto-registration.
    circt.register_dialects(ctx)
    
    with ctx:
        mod = Module.parse(mlir_code)
        print("--- Original IR ---")
        print(mod)

        # 2. Lower to LLVM dialect
        # We need a pipeline that lowers arith and func to LLVM.
        # Note: Pass names might vary slightly depending on MLIR version.
        pipeline = "builtin.module(convert-to-llvm)"
        try:
            pm = PassManager.parse(pipeline)
            pm.run(mod.operation)
        except Exception as e:
            print(f"Error running lowering passes: {e}")
            return

        print("\n--- Lowered to LLVM IR ---")
        print(mod)

    engine = ExecutionEngine(module)

    engine.invoke("main")

    print(f"Result of MLIR execution: {res.value}")




if __name__ == "__main__":
    run_jit()
