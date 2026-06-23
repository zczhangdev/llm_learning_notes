from __future__ import annotations

import torch


def stable_softmax(logits: torch.Tensor, dim: int = -1) -> torch.Tensor:
    shifted = logits - logits.max(dim=dim, keepdim=True).values
    exp = torch.exp(shifted)
    return exp / exp.sum(dim=dim, keepdim=True)


def predict_classes(logits: torch.Tensor) -> torch.Tensor:
    return torch.argmax(stable_softmax(logits, dim=-1), dim=-1)


def embedding_lookup(token_ids: torch.Tensor, embedding_table: torch.Tensor) -> torch.Tensor:
    return embedding_table[token_ids]


def classification_head(x: torch.Tensor, weight: torch.Tensor, bias: torch.Tensor) -> torch.Tensor:
    return x @ weight.T + bias

