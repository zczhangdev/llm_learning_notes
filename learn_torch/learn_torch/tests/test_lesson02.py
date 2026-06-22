from __future__ import annotations

import unittest

import torch

from tests.helpers import load_lesson


class Lesson02Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.lesson = load_lesson("lesson02")
        torch.manual_seed(0)

    def test_manual_mse_loss(self) -> None:
        prediction = torch.tensor([[1.0], [3.0], [2.0]])
        target = torch.tensor([[2.0], [1.0], [2.0]])
        actual = self.lesson.manual_mse_loss(prediction, target)
        expected = ((prediction - target) ** 2).mean()
        torch.testing.assert_close(actual, expected)

    def test_run_linear_regression_step(self) -> None:
        x = torch.tensor([[1.0, 2.0], [2.0, 1.0], [0.5, -1.0]])
        target = torch.tensor([[1.0], [0.5], [-1.0]])
        weight = torch.tensor([[0.2, -0.1]])
        bias = torch.tensor([0.05])
        lr = 0.1

        actual_weight, actual_bias, actual_loss = self.lesson.run_linear_regression_step(
            x=x,
            target=target,
            weight=weight,
            bias=bias,
            lr=lr,
        )

        ref_weight = weight.clone().detach().requires_grad_(True)
        ref_bias = bias.clone().detach().requires_grad_(True)
        prediction = x @ ref_weight.T + ref_bias
        loss = ((prediction - target) ** 2).mean()
        loss.backward()

        with torch.no_grad():
            expected_weight = ref_weight - lr * ref_weight.grad
            expected_bias = ref_bias - lr * ref_bias.grad

        torch.testing.assert_close(actual_weight, expected_weight)
        torch.testing.assert_close(actual_bias, expected_bias)
        self.assertAlmostEqual(actual_loss, float(loss.item()), places=6)


if __name__ == "__main__":
    unittest.main()
