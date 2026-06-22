from __future__ import annotations

import unittest

import torch

from tests.helpers import load_lesson


class Lesson08Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.lesson = load_lesson("lesson08")
        torch.manual_seed(0)

    def test_compare_linear(self) -> None:
        self.assertTrue(self.lesson.compare_linear())

    def test_compare_softmax(self) -> None:
        self.assertTrue(self.lesson.compare_softmax())

    def test_compare_attention(self) -> None:
        self.assertTrue(self.lesson.compare_attention())


if __name__ == "__main__":
    unittest.main()
