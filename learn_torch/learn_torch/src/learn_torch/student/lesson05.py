from __future__ import annotations

import torch
import math


def split_heads(x: torch.Tensor, num_heads: int) -> torch.Tensor:
    b,l,d = x.shape
    return x.reshape(b, l, num_heads, d // num_heads).transpose(1,2)
    raise NotImplementedError("Reshape [batch, seq, embed] into [batch, heads, seq, head_dim].")


def merge_heads(x: torch.Tensor) -> torch.Tensor:
    b,h,l,d = x.shape
    return x.transpose(1,2).reshape(b,l, -1)
    raise NotImplementedError("Merge [batch, heads, seq, head_dim] back to [batch, seq, embed].")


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
    q = x @ q_weight.T + q_bias 
    k = x @ k_weight.T + k_bias
    v = x @ v_weight.T + v_bias

    q,k,v = split_heads(q, num_heads), split_heads(k, num_heads), split_heads(v, num_heads)

    attn = q @ k.transpose(-1, -2) / math.sqrt(q.shape[-1])
    if mask is not None:
        attn = attn.masked_fill(mask, float('-inf'))

    attn = torch.softmax(attn, dim=-1)
    v_out = attn @ v
    v_out = merge_heads(v_out)
    v_out = v_out @ out_weight.T + out_bias 
    return v_out 
    raise NotImplementedError("Project q/k/v, split heads, apply scaled attention, merge heads, project output.")

