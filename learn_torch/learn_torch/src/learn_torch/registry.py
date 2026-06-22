from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict


@dataclass(frozen=True)
class Lesson:
    key: str
    title: str
    focus: str
    demo: Callable[[object], None]


def _demo_lesson01(module: object) -> None:
    import torch

    from learn_torch.checks import describe_tensor, print_section, stable_seed

    stable_seed()
    x = torch.randn(3, 4)
    weight = torch.randn(2, 4)
    bias = torch.randn(2)

    print_section("Input")
    print(describe_tensor("x", x))

    print_section("center_columns")
    centered = module.center_columns(x)
    print(centered)

    print_section("normalize_rows")
    normalized = module.normalize_rows(x)
    print(normalized)

    print_section("batched_linear")
    out = module.batched_linear(x, weight, bias)
    print(out)


def _demo_lesson02(module: object) -> None:
    import torch

    from learn_torch.checks import print_section, stable_seed

    stable_seed()
    x = torch.tensor([[1.0, 2.0], [2.0, 1.0], [3.0, 0.0]])
    target = torch.tensor([[1.5], [1.0], [0.5]])
    weight = torch.tensor([[0.2, -0.4]])
    bias = torch.tensor([0.1])

    print_section("Initial Parameters")
    print("weight =", weight)
    print("bias   =", bias)

    next_weight, next_bias, loss = module.run_linear_regression_step(
        x=x,
        target=target,
        weight=weight,
        bias=bias,
        lr=0.1,
    )

    print_section("After One Step")
    print("loss      =", loss)
    print("weight    =", next_weight)
    print("bias      =", next_bias)


def _demo_lesson03(module: object) -> None:
    import torch

    from learn_torch.checks import print_section, stable_seed

    stable_seed()
    query = torch.randn(1, 4, 8)
    key = torch.randn(1, 4, 8)
    value = torch.randn(1, 4, 8)
    mask = module.causal_mask(seq_len=4)

    print_section("Mask")
    print(mask)

    print_section("Attention Output")
    out = module.scaled_dot_product_attention(query, key, value, mask=mask)
    print(out)


def _demo_lesson04(module: object) -> None:
    import torch

    from learn_torch.checks import print_section, stable_seed

    stable_seed()
    features = torch.randn(4, 5)
    weight = torch.randn(3, 5)
    bias = torch.randn(3)
    token_ids = torch.tensor([[0, 2, 4], [3, 1, 0]])
    embedding_table = torch.randn(6, 4)

    logits = module.classification_head(features, weight, bias)

    print_section("Logits")
    print(logits)

    print_section("Probabilities")
    print(module.stable_softmax(logits, dim=-1))

    print_section("Predicted Classes")
    print(module.predict_classes(logits))

    print_section("Embedding Lookup")
    print(module.embedding_lookup(token_ids, embedding_table))


def _demo_lesson05(module: object) -> None:
    import torch

    from learn_torch.checks import print_section, stable_seed

    stable_seed()
    batch, seq_len, embed_dim, num_heads = 2, 4, 8, 2
    x = torch.randn(batch, seq_len, embed_dim)
    weights = [torch.randn(embed_dim, embed_dim) for _ in range(4)]
    biases = [torch.randn(embed_dim) for _ in range(4)]
    mask = torch.triu(torch.ones(seq_len, seq_len, dtype=torch.bool), diagonal=1)

    print_section("Split Heads")
    print(module.split_heads(x, num_heads).shape)

    print_section("Multi-Head Attention")
    out = module.multi_head_self_attention(
        x=x,
        q_weight=weights[0],
        q_bias=biases[0],
        k_weight=weights[1],
        k_bias=biases[1],
        v_weight=weights[2],
        v_bias=biases[2],
        out_weight=weights[3],
        out_bias=biases[3],
        num_heads=num_heads,
        mask=mask,
    )
    print(out.shape)
    print(out)


def _demo_lesson06(module: object) -> None:
    import torch

    from learn_torch.checks import print_section, stable_seed

    stable_seed()
    batch, seq_len, embed_dim, hidden_dim, num_heads = 2, 4, 8, 16, 2
    x = torch.randn(batch, seq_len, embed_dim)
    params = module.make_transformer_block_params(embed_dim=embed_dim, hidden_dim=hidden_dim)
    mask = torch.triu(torch.ones(seq_len, seq_len, dtype=torch.bool), diagonal=1)

    print_section("Layer Norm")
    print(module.layer_norm(x, params["attn_norm_weight"], params["attn_norm_bias"]).shape)

    print_section("Transformer Block")
    out = module.transformer_block(x=x, params=params, num_heads=num_heads, mask=mask)
    print(out.shape)
    print(out)


def _demo_lesson07(module: object) -> None:
    import torch

    from learn_torch.checks import print_section, stable_seed

    stable_seed()
    model = module.MiniTransformer(
        vocab_size=8,
        max_seq_len=6,
        embed_dim=16,
        hidden_dim=32,
        num_heads=4,
        num_layers=2,
    )
    token_ids = torch.tensor([[0, 1, 2, 3, 4, 5], [1, 2, 3, 4, 5, 6]])
    targets = torch.tensor([[1, 2, 3, 4, 5, 6], [2, 3, 4, 5, 6, 7]])

    print_section("Logits")
    logits = model(token_ids)
    print(logits.shape)

    print_section("Next-Token Loss")
    print(module.next_token_loss(logits, targets))


def _demo_lesson08(module: object) -> None:
    import torch

    from learn_torch.checks import print_section, stable_seed

    stable_seed()
    print_section("Official Comparisons")
    print("linear:", module.compare_linear())
    print("softmax:", module.compare_softmax())
    print("attention:", module.compare_attention())


LESSONS: Dict[str, Lesson] = {
    "lesson01": Lesson(
        key="lesson01",
        title="Tensor Basics and Linear Algebra",
        focus="reshape, broadcasting, normalization, batched linear layers",
        demo=_demo_lesson01,
    ),
    "lesson02": Lesson(
        key="lesson02",
        title="Autograd and One Training Step",
        focus="mse loss, backward, parameter update, no_grad",
        demo=_demo_lesson02,
    ),
    "lesson03": Lesson(
        key="lesson03",
        title="Attention Warmup",
        focus="causal mask and scaled dot-product attention",
        demo=_demo_lesson03,
    ),
    "lesson04": Lesson(
        key="lesson04",
        title="Classification Blocks",
        focus="stable softmax, class prediction, embeddings, classification heads",
        demo=_demo_lesson04,
    ),
    "lesson05": Lesson(
        key="lesson05",
        title="Multi-Head Attention",
        focus="head split, head merge, masked multi-head self-attention",
        demo=_demo_lesson05,
    ),
    "lesson06": Lesson(
        key="lesson06",
        title="Transformer Block",
        focus="layer norm, feed-forward networks, residual transformer blocks",
        demo=_demo_lesson06,
    ),
    "lesson07": Lesson(
        key="lesson07",
        title="Mini Transformer",
        focus="token embeddings, positional embeddings, stacked blocks, next-token loss",
        demo=_demo_lesson07,
    ),
    "lesson08": Lesson(
        key="lesson08",
        title="Compare With Torch",
        focus="validate concept implementations against torch.nn and torch.nn.functional",
        demo=_demo_lesson08,
    ),
}
