from __future__ import annotations

import torch


def layer_norm(
    x: torch.Tensor,
    weight: torch.Tensor,
    bias: torch.Tensor,
    eps: float = 1e-5,
) -> torch.Tensor:
    x_mean = x.mean(dim=-1, keepdim=True)
    variance = ((x - x_mean) ** 2).mean(dim=-1, keepdim=True)
    x = (x - x_mean) / torch.sqrt(variance + eps)
    return x * weight + bias 
    raise NotImplementedError("Normalize the last dimension, then apply learned weight and bias.")


def feed_forward(
    x: torch.Tensor,
    w1: torch.Tensor,
    b1: torch.Tensor,
    w2: torch.Tensor,
    b2: torch.Tensor,
) -> torch.Tensor:
    x = x @ w1.T + b1 
    x = torch.nn.GELU()(x)
    x = x @ w2.T + b2 
    return x 
    raise NotImplementedError("Apply linear -> GELU -> linear.")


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
    raise NotImplementedError("Create the parameter dictionary used by transformer_block.")


def transformer_block(
    *,
    x: torch.Tensor,
    params: dict[str, torch.Tensor],
    num_heads: int,
    mask: torch.Tensor | None = None,
) -> torch.Tensor:
    x1 = layer_norm(x, params['attn_norm_weight'], params['attn_norm_bias'])

    q = x1@params['q_weight'].T + params['q_bias'] 
    k = x1@params['k_weight'].T + params['k_bias']
    v = x1@params['v_weight'].T + params['v_bias']

    b,l,d = q.shape

    q = q.reshape(b,l, num_heads, -1).transpose(1,2)
    k = k.reshape(b,l, num_heads, -1).transpose(1,2)
    v = v.reshape(b,l, num_heads, -1).transpose(1,2)
    import math
    att = q@k.transpose(-1,-2) / math.sqrt(d // num_heads)

    if mask is not None: 
        att = att.masked_fill(mask, float('-inf'))

    v_out = torch.softmax(att,dim=-1) @ v

    v_out = v_out.transpose(1,2).reshape(b,l,-1)

    v_out = v_out @ params['out_weight'].T + params['out_bias']

    v_out_0 = v_out + x 
 
    v_out = layer_norm(v_out_0 , params['ff_norm_weight'], params['ff_norm_bias'])

    v_out = feed_forward(v_out, params['ff1_weight'], params['ff1_bias'], params['ff2_weight'], params['ff2_bias'])

    return v_out + v_out_0
    raise NotImplementedError("Implement pre-norm attention, residual, pre-norm feed-forward, residual.")

