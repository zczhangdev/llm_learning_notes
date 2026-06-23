from __future__ import annotations

import torch


def center_columns(x: torch.Tensor) -> torch.Tensor:
    return x - x.mean(dim=0, keepdim=True)
    raise NotImplementedError("Subtract the mean of each column from x.")


def normalize_rows(x: torch.Tensor, eps: float = 1e-6) -> torch.Tensor:
    norm = (x ** 2).sum(dim=-1, keepdim=True).sqrt()
    return x / (norm + eps)
    raise NotImplementedError("Normalize each row to unit length with an epsilon for safety.")


def batched_linear(x: torch.Tensor, weight: torch.Tensor, bias: torch.Tensor) -> torch.Tensor:
    return x @ weight.transpose(0,1) + bias 
    raise NotImplementedError("Implement x @ weight.T + bias.")

