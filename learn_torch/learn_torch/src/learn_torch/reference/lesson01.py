from __future__ import annotations

import torch


def center_columns(x: torch.Tensor) -> torch.Tensor:
    return x - x.mean(dim=0, keepdim=True)


def normalize_rows(x: torch.Tensor, eps: float = 1e-6) -> torch.Tensor:
    norms = torch.linalg.norm(x, dim=1, keepdim=True)
    return x / (norms + eps)


def batched_linear(x: torch.Tensor, weight: torch.Tensor, bias: torch.Tensor) -> torch.Tensor:
    return x @ weight.T + bias

