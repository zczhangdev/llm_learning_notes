from __future__ import annotations

import argparse
import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"

if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from learn_torch.registry import LESSONS


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run a learn_torch lesson.")
    parser.add_argument("--lesson", choices=sorted(LESSONS), required=True)
    parser.add_argument(
        "--impl",
        choices=("reference", "student"),
        default="reference",
        help="Choose the implementation to run.",
    )
    return parser.parse_args()


def load_module(impl: str, lesson: str):
    return importlib.import_module(f"learn_torch.{impl}.{lesson}")


def main() -> None:
    args = parse_args()
    module = load_module(args.impl, args.lesson)
    lesson = LESSONS[args.lesson]

    print(f"[{args.lesson}] {lesson.title}")
    print(f"Focus: {lesson.focus}")
    print(f"Implementation: {args.impl}")
    print("-" * 60)

    try:
        lesson.demo(module)
    except NotImplementedError as exc:
        print("This lesson is still incomplete in the student implementation.")
        print(f"Hint: {exc}")
        print("")
        print(f"Edit: {ROOT / 'src' / 'learn_torch' / 'student' / f'{args.lesson}.py'}")


if __name__ == "__main__":
    main()

