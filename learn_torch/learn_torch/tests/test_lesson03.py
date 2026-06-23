from __future__ import annotations

import unittest

import torch

from tests.helpers import load_lesson


class Lesson03Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.lesson = load_lesson("lesson03")
        torch.manual_seed(0)

    def test_causal_mask(self) -> None:
        actual = self.lesson.causal_mask(4)
        expected = torch.tensor(
            [
                [False, True, True, True],
                [False, False, True, True],
                [False, False, False, True],
                [False, False, False, False],
            ]
        )
        self.assertTrue(torch.equal(actual, expected))

    def test_scaled_dot_product_attention(self) -> None:
        query = torch.randn(2, 3, 4)
        key = torch.randn(2, 3, 4)
        value = torch.randn(2, 3, 5)
        mask = self.lesson.causal_mask(3)

        actual = self.lesson.scaled_dot_product_attention(query, key, value, mask=mask)

        scores = query @ key.transpose(-2, -1)
        scores = scores / torch.sqrt(torch.tensor(query.size(-1), dtype=query.dtype))
        scores = scores.masked_fill(mask, float("-inf"))
        weights = torch.softmax(scores, dim=-1)
        expected = weights @ value

        torch.testing.assert_close(actual, expected)


if __name__ == "__main__":
    unittest.main()
