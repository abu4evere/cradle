"""The engine of D:/mindlab/portable/fast/core.cpp (27 Dec 2026 state) with ONE function more, pb_forget. A copy for a look with practice Bobs; the engine of Bob himself is not touched."""
import sys
from pathlib import Path

sys.path[:0] = ["D:/mindlab"]
from portable.fast import build as B

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    B.HERE = HERE
    print("built", B.build(HERE / "libpbrain.dll"))
