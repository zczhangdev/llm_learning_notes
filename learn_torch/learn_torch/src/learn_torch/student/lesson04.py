from __future__ import annotations

import torch


def stable_softmax(logits: torch.Tensor, dim: int = -1) -> torch.Tensor:
    max_logits = torch.max(logits, dim=dim, keepdim=True).values
    logits = logits-max_logits
    return torch.softmax(logits, dim=dim)
    raise NotImplementedError("Subtract the max value before exponentiating, then normalize along dim.")


def predict_classes(logits: torch.Tensor) -> torch.Tensor:
    prob = stable_softmax(logits)
    max_idx = torch.max(prob, dim=-1).indices
    return max_idx
    raise NotImplementedError("Convert logits to probabilities and return the class index with highest probability.")


def embedding_lookup(token_ids: torch.Tensor, embedding_table: torch.Tensor) -> torch.Tensor:
    embedding = torch.nn.Embedding.from_pretrained(embedding_table)
    return embedding(token_ids)
    raise NotImplementedError("Use token_ids to index rows from embedding_table.")


def classification_head(x: torch.Tensor, weight: torch.Tensor, bias: torch.Tensor) -> torch.Tensor:
    pred = x @ weight.T + bias 
    return pred
    raise NotImplementedError("Implement x @ weight.T + bias.")

