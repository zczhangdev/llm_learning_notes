from __future__ import annotations

import unittest

import torch
import torch.nn.functional as F

from tests.helpers import load_lesson


class Lesson06Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.lesson = load_lesson("lesson06")
        torch.manual_seed(0)

    def test_layer_norm_matches_torch(self) -> None:
        x = torch.randn(2, 3, 4)
        weight = torch.randn(4)
        bias = torch.randn(4)
        actual = self.lesson.layer_norm(x, weight, bias)
        expected = F.layer_norm(x, normalized_shape=(4,), weight=weight, bias=bias)
        torch.testing.assert_close(actual, expected)

    def test_feed_forward_matches_manual(self) -> None:
        x = torch.randn(2, 3, 4)
        w1 = torch.randn(7, 4)
        b1 = torch.randn(7)
        w2 = torch.randn(4, 7)
        b2 = torch.randn(4)
        actual = self.lesson.feed_forward(x, w1, b1, w2, b2)
        expected = F.gelu(x @ w1.T + b1) @ w2.T + b2
        torch.testing.assert_close(actual, expected)

    def test_transformer_block_matches_manual_pre_norm(self) -> None:
        batch, seq_len, embed_dim, hidden_dim, num_heads = 2, 4, 8, 16, 2
        x = torch.randn(batch, seq_len, embed_dim, requires_grad=True)
        params = self.lesson.make_transformer_block_params(
            embed_dim=embed_dim,
            hidden_dim=hidden_dim,
        )
        mask = torch.triu(torch.ones(seq_len, seq_len, dtype=torch.bool), diagonal=1)

        actual = self.lesson.transformer_block(
            x=x,
            params=params,
            num_heads=num_heads,
            mask=mask,
        )

        def linear(tensor: torch.Tensor, weight: torch.Tensor, bias: torch.Tensor) -> torch.Tensor:
            return tensor @ weight.T + bias

        def split_heads(tensor: torch.Tensor) -> torch.Tensor:
            head_dim = embed_dim // num_heads
            return tensor.view(batch, seq_len, num_heads, head_dim).transpose(1, 2)

        attn_input = F.layer_norm(
            x,
            normalized_shape=(embed_dim,),
            weight=params["attn_norm_weight"],
            bias=params["attn_norm_bias"],
        )
        query = split_heads(linear(attn_input, params["q_weight"], params["q_bias"]))
        key = split_heads(linear(attn_input, params["k_weight"], params["k_bias"]))
        value = split_heads(linear(attn_input, params["v_weight"], params["v_bias"]))

        scores = query @ key.transpose(-2, -1)
        scores = scores / torch.sqrt(torch.tensor(embed_dim // num_heads, dtype=x.dtype))
        scores = scores.masked_fill(mask, float("-inf"))
        weights = torch.softmax(scores, dim=-1)
        context = weights @ value
        merged = context.transpose(1, 2).contiguous().view(batch, seq_len, embed_dim)
        attn_out = linear(merged, params["out_weight"], params["out_bias"])
        after_attention = x + attn_out

        ff_input = F.layer_norm(
            after_attention,
            normalized_shape=(embed_dim,),
            weight=params["ff_norm_weight"],
            bias=params["ff_norm_bias"],
        )
        ff_out = F.gelu(linear(ff_input, params["ff1_weight"], params["ff1_bias"]))
        ff_out = linear(ff_out, params["ff2_weight"], params["ff2_bias"])
        expected = after_attention + ff_out

        self.assertEqual(actual.shape, x.shape)
        torch.testing.assert_close(actual, expected)
        actual.sum().backward()
        self.assertIsNotNone(x.grad)


if __name__ == "__main__":
    unittest.main()
