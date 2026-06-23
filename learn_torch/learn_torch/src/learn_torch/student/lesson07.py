from __future__ import annotations

import torch

class transformer_block(torch.nn.Module):
    def __init(
            self,
            *,
            embed_dim : int,
            num_heads: int,
            hidden_dim: int
    ) -> None:
        super().__init__()
        self.layer_norm = torch.nn.LayerNorm(embed_dim)
        self.attention = torch.nn.MultiheadAttention(embed_dim, num_heads)
        self.ffn = torch.nn.Sequential(
            torch.nn.Linear(hidden_dim, hidden_dim),
            torch.nn.GELU(),
            torch.nn.Linear(hidden_dim, hidden_dim)
        )

    def foward(self, x: torch.tensor) -> torch.tensor:
        x1 = self.layer_norm(x)
        x1 = self.attention(x1)
        x1 = x1 + x 
        x2 = self.ffn(self.layer_norm(x1))
        return x2 + x1


class MiniTransformer(torch.nn.Module):
    def __init__(
        self,
        *,
        vocab_size: int,
        max_seq_len: int,
        embed_dim: int,
        hidden_dim: int,
        num_heads: int,
        num_layers: int,
    ) -> None:
        super().__init__()
        self.embedding_layer = torch.nn.Embedding(vocab_size, embed_dim)
        self.max_seq_len = max_seq_len

        
        raise NotImplementedError("Build embeddings, transformer blocks, final norm, and output head.")


def next_token_loss(logits: torch.Tensor, targets: torch.Tensor) -> torch.Tensor:
    raise NotImplementedError("Flatten logits and targets, then use cross entropy.")


def train_step(
    model: MiniTransformer,
    token_ids: torch.Tensor,
    targets: torch.Tensor,
    optimizer: torch.optim.Optimizer,
) -> float:
    raise NotImplementedError("Run one optimizer step for next-token prediction.")

