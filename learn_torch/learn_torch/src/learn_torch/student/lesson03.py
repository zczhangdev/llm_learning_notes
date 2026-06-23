from __future__ import annotations
import math

import torch


def causal_mask(seq_len: int) -> torch.Tensor:
    return torch.triu(torch.ones(seq_len, seq_len, dtype=bool), diagonal=1)
    raise NotImplementedError("Return an upper-triangular boolean mask that hides future tokens.")


def scaled_dot_product_attention(
    query: torch.Tensor,
    key: torch.Tensor,
    value: torch.Tensor,
    mask: torch.Tensor | None = None,
) -> torch.Tensor:
    _,lq,d = query.shape
    len = key.shape
  
    attn = query @ key.transpose(2, 1) / math.sqrt(d)
    if mask is not None:
        attn = attn.masked_fill(mask, float('-inf'))
    attn = torch.softmax(attn, dim=-1) 


    v_out = attn @ value

    return v_out 
    raise NotImplementedError("Implement attention scores, scale by sqrt(d_k), apply mask, softmax, then multiply by value.")

