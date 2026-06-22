from __future__ import annotations

import torch


def manual_mse_loss(prediction: torch.Tensor, target: torch.Tensor) -> torch.Tensor:
    diff = prediction - target
    return (diff * diff).mean()


def run_linear_regression_step(
    *,
    x: torch.Tensor,
    target: torch.Tensor,
    weight: torch.Tensor,
    bias: torch.Tensor,
    lr: float,
) -> tuple[torch.Tensor, torch.Tensor, float]:
    weight_param = weight.clone().detach().requires_grad_(True)
    bias_param = bias.clone().detach().requires_grad_(True)

    prediction = x @ weight_param.T + bias_param
    loss = manual_mse_loss(prediction, target)
    loss.backward()

    with torch.no_grad():
        next_weight = weight_param - lr * weight_param.grad
        next_bias = bias_param - lr * bias_param.grad

    return next_weight.detach(), next_bias.detach(), float(loss.item())

