from __future__ import annotations

import torch


def manual_mse_loss(prediction: torch.Tensor, target: torch.Tensor) -> torch.Tensor:
    return torch.mean((prediction - target) ** 2)

    # y = (prediction - target) ** 2
    # return y.mean()
    
    
    raise NotImplementedError("Return the mean squared error between prediction and target.")


def run_linear_regression_step(
    *,
    x: torch.Tensor,
    target: torch.Tensor,
    weight: torch.Tensor,
    bias: torch.Tensor,
    lr: float,
) -> tuple[torch.Tensor, torch.Tensor, float]:
    y = x @ weight.T + bias
    mse = manual_mse_loss(y, target)
    mse.backward()

    weight = weight - weight.grad * lr
    bias = bias - bias.grad * lr 
    raise NotImplementedError("Use autograd to compute one training step and return updated parameters plus loss.")

