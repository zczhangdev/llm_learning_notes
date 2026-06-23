# Learn Torch

一个为“边学边实现”设计的 `torch` 学习项目。

目标不是一次性读完 Transformer，而是把它拆成一串可以独立运行、独立验证的小台阶：

1. 先熟悉 tensor 的形状、广播、索引、矩阵乘法。
2. 再掌握 autograd、loss、参数更新。
3. 接着实现线性层、softmax、mask、attention。
4. 最后把这些小模块拼成一个最小可用 Transformer。

## 设计原则

- 每一课都可以单独运行。
- 每一课都有 `reference` 和 `student` 两套实现。
- `reference` 用来观察正确行为。
- `student` 用来亲手实现。
- 测试会把你的实现和期望结果进行对比。

## 目录结构

```text
docs/                 学习路线与阶段目标
exercises/            课程运行入口
scripts/              预留给后续训练脚本
src/learn_torch/
  checks.py           验证工具
  registry.py         课程注册表
  reference/          参考实现
  student/            你的实现入口
tests/                单元测试
```

## 推荐学习方式

1. 先运行参考实现，观察输入、输出和张量形状。
2. 打开 `src/learn_torch/student/` 下对应文件，自行完成函数。
3. 运行单课 demo，确认功能表现合理。
4. 运行测试，确认实现正确。
5. 再进入下一课。

## 运行方式

本项目推荐使用仓库内的独立 Python 环境：

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

运行某一课的参考实现：

```bash
.venv/bin/python exercises/run_lesson.py --lesson lesson01 --impl reference
```

运行自己的实现：

```bash
.venv/bin/python exercises/run_lesson.py --lesson lesson01 --impl student
```

验证参考实现：

```bash
.venv/bin/python -m unittest discover -s tests
```

验证自己的实现：

```bash
LEARN_TORCH_IMPL=student .venv/bin/python -m unittest discover -s tests
```

## 课程

- `lesson01`: tensor 基础操作、广播、矩阵乘法
- `lesson02`: autograd、MSE、一次梯度下降
- `lesson03`: causal mask、scaled dot-product attention
- `lesson04`: stable softmax、分类头、embedding lookup
- `lesson05`: split heads、merge heads、multi-head self-attention
- `lesson06`: layer norm、feed-forward、pre-norm transformer block
- `lesson07`: mini Transformer、next-token loss、单步训练
- `lesson08`: 和 `torch.nn.functional` 官方实现对照

## 学习路线

完整路线见 [docs/roadmap.md](/Users/bytedance/Documents/learn_torch/docs/roadmap.md)。
