from __future__ import annotations

import torch
import torch.nn.functional as F

from learn_torch.reference.lesson03 import causal_mask, scaled_dot_product_attention
from learn_torch.reference.lesson04 import classification_head, stable_softmax


def compare_linear() -> bool:
    x = torch.randn(3, 4)
    weight = torch.randn(2, 4)
    bias = torch.randn(2)
    ours = classification_head(x, weight, bias)
    official = F.linear(x, weight, bias)
    return bool(torch.allclose(ours, official))


def compare_softmax() -> bool:
    logits = torch.randn(2, 5) * 5.0
    ours = stable_softmax(logits, dim=-1)
    official = F.softmax(logits, dim=-1)
    return bool(torch.allclose(ours, official))


def compare_attention() -> bool:
    query = torch.randn(2, 4, 8)
    key = torch.randn(2, 4, 8)
    value = torch.randn(2, 4, 6)
    mask = causal_mask(seq_len=4)
    ours = scaled_dot_product_attention(query, key, value, mask=mask)
    official = F.scaled_dot_product_attention(query, key, value, attn_mask=~mask)
    return bool(torch.allclose(ours, official, atol=1e-6, rtol=1e-5))

