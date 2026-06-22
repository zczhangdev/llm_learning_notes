from __future__ import annotations

import torch

from learn_torch.reference.lesson05 import multi_head_self_attention


def layer_norm(
    x: torch.Tensor,
    weight: torch.Tensor,
    bias: torch.Tensor,
    eps: float = 1e-5,
) -> torch.Tensor:
    mean = x.mean(dim=-1, keepdim=True)
    variance = ((x - mean) ** 2).mean(dim=-1, keepdim=True)
    normalized = (x - mean) / torch.sqrt(variance + eps)
    return normalized * weight + bias


def feed_forward(
    x: torch.Tensor,
    w1: torch.Tensor,
    b1: torch.Tensor,
    w2: torch.Tensor,
    b2: torch.Tensor,
) -> torch.Tensor:
    hidden = torch.nn.functional.gelu(x @ w1.T + b1)
    return hidden @ w2.T + b2


def make_transformer_block_params(embed_dim: int, hidden_dim: int) -> dict[str, torch.Tensor]:
    return {
        "attn_norm_weight": torch.ones(embed_dim),
        "attn_norm_bias": torch.zeros(embed_dim),
        "q_weight": torch.randn(embed_dim, embed_dim) * 0.02,
        "q_bias": torch.zeros(embed_dim),
        "k_weight": torch.randn(embed_dim, embed_dim) * 0.02,
        "k_bias": torch.zeros(embed_dim),
        "v_weight": torch.randn(embed_dim, embed_dim) * 0.02,
        "v_bias": torch.zeros(embed_dim),
        "out_weight": torch.randn(embed_dim, embed_dim) * 0.02,
        "out_bias": torch.zeros(embed_dim),
        "ff_norm_weight": torch.ones(embed_dim),
        "ff_norm_bias": torch.zeros(embed_dim),
        "ff1_weight": torch.randn(hidden_dim, embed_dim) * 0.02,
        "ff1_bias": torch.zeros(hidden_dim),
        "ff2_weight": torch.randn(embed_dim, hidden_dim) * 0.02,
        "ff2_bias": torch.zeros(embed_dim),
    }


def transformer_block(
    *,
    x: torch.Tensor,
    params: dict[str, torch.Tensor],
    num_heads: int,
    mask: torch.Tensor | None = None,
) -> torch.Tensor:
    attn_input = layer_norm(x, params["attn_norm_weight"], params["attn_norm_bias"])
    attn_out = multi_head_self_attention(
        x=attn_input,
        q_weight=params["q_weight"],
        q_bias=params["q_bias"],
        k_weight=params["k_weight"],
        k_bias=params["k_bias"],
        v_weight=params["v_weight"],
        v_bias=params["v_bias"],
        out_weight=params["out_weight"],
        out_bias=params["out_bias"],
        num_heads=num_heads,
        mask=mask,
    )
    x = x + attn_out

    ff_input = layer_norm(x, params["ff_norm_weight"], params["ff_norm_bias"])
    ff_out = feed_forward(
        ff_input,
        params["ff1_weight"],
        params["ff1_bias"],
        params["ff2_weight"],
        params["ff2_bias"],
    )
    return x + ff_out

