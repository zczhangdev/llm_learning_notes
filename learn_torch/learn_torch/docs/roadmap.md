# 学习路线

这个项目按“从局部正确到系统正确”的方式推进。

## Phase 1: Tensor 基础

目标：

- 熟悉 `shape`、`dtype`、`device`
- 掌握 `reshape`、`transpose`、`unsqueeze`、`squeeze`
- 理解广播和批量矩阵乘法

建议实现：

- 行归一化
- 列中心化
- 批量线性变换

## Phase 2: Autograd 与训练闭环

目标：

- 理解 `requires_grad`
- 会用 `loss.backward()`
- 理解参数更新时为什么要配合 `torch.no_grad()`

建议实现：

- MSE loss
- 单层线性回归
- 一步 SGD 更新

## Phase 3: 分类常用块

目标：

- 理解 logits 和 probabilities
- 掌握 `softmax`、`argmax`
- 熟悉 embedding 的输入输出形状

建议实现：

- 手写 softmax
- 分类头
- token embedding lookup

## Phase 4: Attention 预热

目标：

- 理解 query、key、value
- 理解为什么要除以 `sqrt(d_k)`
- 理解 mask 的作用

建议实现：

- causal mask
- scaled dot-product attention

## Phase 5: Multi-Head Attention

目标：

- 理解 head 拆分与拼接
- 掌握 `[batch, seq, dim]` 到 `[batch, heads, seq, head_dim]` 的变换

建议实现：

- head split / merge
- multi-head self-attention

## Phase 6: Transformer Block

目标：

- 组合 attention、残差、layer norm、MLP
- 理解 block 的前向传播

建议实现：

- feed-forward
- residual connection
- pre-norm transformer block

## Phase 7: Mini Transformer

目标：

- 将 embedding、position encoding、stacked blocks 组合起来
- 让模型在一个很小的数据集上过拟合，确认训练链路正确

建议实现：

- character-level language model
- next-token prediction

## Phase 8: 对照官方模块

目标：

- 用自己的实现和 `torch.nn` / `torch.nn.functional` 对照
- 理解哪些地方是“概念实现”，哪些地方是“工程实现”

建议对照：

- `nn.Linear`
- `F.softmax`
- `F.scaled_dot_product_attention`
- `nn.MultiheadAttention`
- `nn.TransformerEncoderLayer`

