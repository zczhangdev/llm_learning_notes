from __future__ import annotations

import math
from typing import Iterable

import torch


def assert_close(actual: torch.Tensor, expected: torch.Tensor, *, atol: float = 1e-6, rtol: float = 1e-5) -> None:
    torch.testing.assert_close(actual, expected, atol=atol, rtol=rtol)


def pretty_shape(tensor: torch.Tensor) -> str:
    return " x ".join(str(dim) for dim in tensor.shape)


def describe_tensor(name: str, tensor: torch.Tensor) -> str:
    return f"{name}: shape=({pretty_shape(tensor)}), dtype={tensor.dtype}, mean={tensor.float().mean().item():.4f}"


def print_section(title: str) -> None:
    print("")
    print(title)
    print("=" * len(title))


def stable_seed(seed: int = 7) -> None:
    torch.manual_seed(seed)


def sqrt_dim(value: int) -> float:
    return math.sqrt(float(value))

