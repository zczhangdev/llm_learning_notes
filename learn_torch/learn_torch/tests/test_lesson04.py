from __future__ import annotations

import unittest

import torch
import torch.nn.functional as F

from tests.helpers import load_lesson


class Lesson04Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.lesson = load_lesson("lesson04")
        torch.manual_seed(0)

    def test_stable_softmax_matches_torch(self) -> None:
        logits = torch.tensor([[1000.0, 1001.0, 999.0], [-5.0, 0.0, 5.0]])
        actual = self.lesson.stable_softmax(logits, dim=-1)
        expected = F.softmax(logits, dim=-1)
        torch.testing.assert_close(actual, expected)

    def test_predict_classes(self) -> None:
        logits = torch.tensor([[0.1, 4.0, -1.0], [3.0, 2.0, 1.0]])
        actual = self.lesson.predict_classes(logits)
        expected = torch.tensor([1, 0])
        self.assertTrue(torch.equal(actual, expected))

    def test_embedding_lookup(self) -> None:
        token_ids = torch.tensor([[0, 2], [3, 1]])
        embedding_table = torch.arange(20, dtype=torch.float32).view(5, 4)
        actual = self.lesson.embedding_lookup(token_ids, embedding_table)
        expected = embedding_table[token_ids]
        torch.testing.assert_close(actual, expected)

    def test_classification_head(self) -> None:
        x = torch.randn(4, 5)
        weight = torch.randn(3, 5)
        bias = torch.randn(3)
        actual = self.lesson.classification_head(x, weight, bias)
        expected = F.linear(x, weight, bias)
        torch.testing.assert_close(actual, expected)


if __name__ == "__main__":
    unittest.main()
