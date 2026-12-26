"""
Shared access to the numba kernels that live inside logistic_mandelbrot.py.

logistic_mandelbrot.py is a flat script: importing it would build the volume,
open a window and start the render loop. So instead of importing it, we lift
the handful of pure numba functions out of it, write them to a real module
file, and import that.

Writing a real file (rather than exec'ing the AST) matters: numba's
`cache=True` needs an importable module to key its on-disk cache against, and
tracebacks stay readable.

The extracted module is cached in the OS temp dir under a hash of the source,
so it regenerates by itself whenever logistic_mandelbrot.py changes.
"""

import ast
import hashlib
import importlib.util
import sys
import tempfile
from pathlib import Path

# The functions we need for volume generation, and nothing else. Named
# explicitly rather than sliced by line number so that edits to
# logistic_mandelbrot.py cannot silently change what gets picked up.
WANTED = [
    "linear_interp",
    "pix2point",
    "make_mandelbrot",
    "antialias",
    "make_triplebrot",
]

SOURCE = (Path(__file__).resolve().parent.parent / "visualizations"
          / "logistic_mandelbrot.py")

HEADER = '''"""
AUTO-GENERATED -- do not edit.

Numba kernels lifted out of logistic_mandelbrot.py by tools/_kernels.py.
Edit the original script instead; this file is rebuilt automatically.
"""

import numpy as np
from numba import njit, jit, prange

'''


def _extract(source_path):
    """Return the source text of the wanted functions, plus the imports they need."""
    src = source_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(source_path))

    found = {
        node.name: node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name in WANTED
    }

    missing = [name for name in WANTED if name not in found]
    if missing:
        raise RuntimeError(
            f"{source_path.name} does not define {', '.join(missing)} at module level "
            f"any more -- tools/_kernels.py needs updating."
        )

    # Keep the original order so definitions precede their callers.
    body = [found[name] for name in WANTED]
    return HEADER + ast.unparse(ast.Module(body=body, type_ignores=[])) + "\n"


def load():
    """Build (or reuse) the extracted kernel module and return it."""
    code = _extract(SOURCE)
    digest = hashlib.sha256(code.encode("utf-8")).hexdigest()[:16]

    cache_dir = Path(tempfile.gettempdir()) / "chaos_kernels"
    cache_dir.mkdir(exist_ok=True)
    module_path = cache_dir / f"kernels_{digest}.py"

    if not module_path.exists():
        # Write via a temp file so a concurrent run never imports a half-written module.
        tmp = module_path.with_suffix(".py.tmp")
        tmp.write_text(code, encoding="utf-8")
        tmp.replace(module_path)

    name = f"chaos_kernels_{digest}"
    if name in sys.modules:
        return sys.modules[name]

    spec = importlib.util.spec_from_file_location(name, module_path)
    module = importlib.util.module_from_spec(spec)

    # Both of these are needed before exec_module, not after. numba's
    # `cache=True` pickles the module name into its on-disk cache and calls
    # importlib.import_module() on it when reloading; without the sys.modules
    # entry and an importable location, the second run dies with
    # "ModuleNotFoundError: No module named '<dynamic>'".
    sys.modules[name] = module
    if str(cache_dir) not in sys.path:
        sys.path.append(str(cache_dir))

    try:
        spec.loader.exec_module(module)
    except Exception:
        del sys.modules[name]
        raise
    return module
