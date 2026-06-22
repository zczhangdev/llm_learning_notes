from __future__ import annotations

import unittest

import torch

from tests.helpers import load_lesson


class Lesson01Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.lesson = load_lesson("lesson01")
        torch.manual_seed(0)

    def test_center_columns(self) -> None:
        x = torch.randn(5, 3)
        actual = self.lesson.center_columns(x)
        expected = x - x.mean(dim=0, keepdim=True)
        torch.testing.assert_close(actual, expected)

    def test_normalize_rows(self) -> None:
        x = torch.tensor([[3.0, 4.0], [5.0, 12.0]])
        actual = self.lesson.normalize_rows(x)
        expected = torch.tensor([[0.6, 0.8], [5.0 / 13.0, 12.0 / 13.0]])
        torch.testing.assert_close(actual, expected)

    def test_batched_linear(self) -> None:
        x = torch.randn(4, 6)
        weight = torch.randn(3, 6)
        bias = torch.randn(3)
        actual = self.lesson.batched_linear(x, weight, bias)
        expected = x @ weight.T + bias
        torch.testing.assert_close(actual, expected)


if __name__ == "__main__":
    unittest.main()
