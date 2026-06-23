from __future__ import annotations

import torch

from learn_torch.checks import sqrt_dim


def split_heads(x: torch.Tensor, num_heads: int) -> torch.Tensor:
    batch, seq_len, embed_dim = x.shape
    if embed_dim % num_heads != 0:
        raise ValueError("embed_dim must be divisible by num_heads")
    head_dim = embed_dim // num_heads
    return x.view(batch, seq_len, num_heads, head_dim).transpose(1, 2)


def merge_heads(x: torch.Tensor) -> torch.Tensor:
    batch, num_heads, seq_len, head_dim = x.shape
    return x.transpose(1, 2).contiguous().view(batch, seq_len, num_heads * head_dim)


def linear(x: torch.Tensor, weight: torch.Tensor, bias: torch.Tensor) -> torch.Tensor:
    return x @ weight.T + bias


def multi_head_self_attention(
    *,
    x: torch.Tensor,
    q_weight: torch.Tensor,
    q_bias: torch.Tensor,
    k_weight: torch.Tensor,
    k_bias: torch.Tensor,
    v_weight: torch.Tensor,
    v_bias: torch.Tensor,
    out_weight: torch.Tensor,
    out_bias: torch.Tensor,
    num_heads: int,
    mask: torch.Tensor | None = None,
) -> torch.Tensor:
    query = split_heads(linear(x, q_weight, q_bias), num_heads)
    key = split_heads(linear(x, k_weight, k_bias), num_heads)
    value = split_heads(linear(x, v_weight, v_bias), num_heads)

    scores = query @ key.transpose(-2, -1)
    scores = scores / sqrt_dim(query.size(-1))

    if mask is not None:
        scores = scores.masked_fill(mask, float("-inf"))

    weights = torch.softmax(scores, dim=-1)
    context = weights @ value
    return linear(merge_heads(context), out_weight, out_bias)

