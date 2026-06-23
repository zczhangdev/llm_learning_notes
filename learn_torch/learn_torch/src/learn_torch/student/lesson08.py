from __future__ import annotations


def compare_linear() -> bool:
    raise NotImplementedError("Compare your classification_head with torch.nn.functional.linear.")


def compare_softmax() -> bool:
    raise NotImplementedError("Compare your stable_softmax with torch.nn.functional.softmax.")


def compare_attention() -> bool:
    raise NotImplementedError("Compare your attention implementation with torch.nn.functional.scaled_dot_product_attention.")

