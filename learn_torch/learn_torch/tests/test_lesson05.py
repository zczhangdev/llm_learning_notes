from __future__ import annotations

import unittest

import torch

from tests.helpers import load_lesson


class Lesson05Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.lesson = load_lesson("lesson05")
        torch.manual_seed(0)

    def test_split_and_merge_heads_roundtrip(self) -> None:
        x = torch.randn(2, 4, 8)
        split = self.lesson.split_heads(x, num_heads=2)
        self.assertEqual(split.shape, (2, 2, 4, 4))
        merged = self.lesson.merge_heads(split)
        torch.testing.assert_close(merged, x)

    def test_multi_head_self_attention_matches_manual(self) -> None:
        batch, seq_len, embed_dim, num_heads = 2, 3, 8, 2
        x = torch.randn(batch, seq_len, embed_dim)
        q_weight = torch.randn(embed_dim, embed_dim)
        q_bias = torch.randn(embed_dim)
        k_weight = torch.randn(embed_dim, embed_dim)
        k_bias = torch.randn(embed_dim)
        v_weight = torch.randn(embed_dim, embed_dim)
        v_bias = torch.randn(embed_dim)
        out_weight = torch.randn(embed_dim, embed_dim)
        out_bias = torch.randn(embed_dim)
        mask = torch.triu(torch.ones(seq_len, seq_len, dtype=torch.bool), diagonal=1)

        actual = self.lesson.multi_head_self_attention(
            x=x,
            q_weight=q_weight,
            q_bias=q_bias,
            k_weight=k_weight,
            k_bias=k_bias,
            v_weight=v_weight,
            v_bias=v_bias,
            out_weight=out_weight,
            out_bias=out_bias,
            num_heads=num_heads,
            mask=mask,
        )

        def split(tensor: torch.Tensor) -> torch.Tensor:
            return tensor.view(batch, seq_len, num_heads, embed_dim // num_heads).transpose(1, 2)

        query = split(x @ q_weight.T + q_bias)
        key = split(x @ k_weight.T + k_bias)
        value = split(x @ v_weight.T + v_bias)
        scores = query @ key.transpose(-2, -1)
        scores = scores / torch.sqrt(torch.tensor(embed_dim // num_heads, dtype=x.dtype))
        scores = scores.masked_fill(mask, float("-inf"))
        weights = torch.softmax(scores, dim=-1)
        context = weights @ value
        merged = context.transpose(1, 2).contiguous().view(batch, seq_len, embed_dim)
        expected = merged @ out_weight.T + out_bias

        torch.testing.assert_close(actual, expected)


if __name__ == "__main__":
    unittest.main()
