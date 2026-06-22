from __future__ import annotations

import importlib
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"

if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


def load_lesson(name: str):
    impl = os.environ.get("LEARN_TORCH_IMPL", "reference")
    return importlib.import_module(f"learn_torch.{impl}.{name}")

