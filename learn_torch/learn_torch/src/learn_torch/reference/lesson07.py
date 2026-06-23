from __future__ import annotations

import torch


class TransformerBlock(torch.nn.Module):
    def __init__(self, embed_dim: int, hidden_dim: int, num_heads: int) -> None:
        super().__init__()
        self.attn_norm = torch.nn.LayerNorm(embed_dim)
        self.attn = torch.nn.MultiheadAttention(embed_dim, num_heads, batch_first=True)
        self.ff_norm = torch.nn.LayerNorm(embed_dim)
        self.ff = torch.nn.Sequential(
            torch.nn.Linear(embed_dim, hidden_dim),
            torch.nn.GELU(),
            torch.nn.Linear(hidden_dim, embed_dim),
        )

    def forward(self, x: torch.Tensor, mask: torch.Tensor | None = None) -> torch.Tensor:
        attn_input = self.attn_norm(x)
        attn_out, _ = self.attn(attn_input, attn_input, attn_input, attn_mask=mask, need_weights=False)
        x = x + attn_out
        return x + self.ff(self.ff_norm(x))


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
        self.max_seq_len = max_seq_len
        self.token_embedding = torch.nn.Embedding(vocab_size, embed_dim)
        self.position_embedding = torch.nn.Embedding(max_seq_len, embed_dim)
        self.blocks = torch.nn.ModuleList(
            [TransformerBlock(embed_dim, hidden_dim, num_heads) for _ in range(num_layers)]
        )
        self.final_norm = torch.nn.LayerNorm(embed_dim)
        self.output_head = torch.nn.Linear(embed_dim, vocab_size)

    def forward(self, token_ids: torch.Tensor) -> torch.Tensor:
        batch, seq_len = token_ids.shape
        if seq_len > self.max_seq_len:
            raise ValueError("sequence length exceeds max_seq_len")

        positions = torch.arange(seq_len, device=token_ids.device).unsqueeze(0).expand(batch, seq_len)
        x = self.token_embedding(token_ids) + self.position_embedding(positions)
        mask = torch.triu(torch.ones(seq_len, seq_len, dtype=torch.bool, device=token_ids.device), diagonal=1)

        for block in self.blocks:
            x = block(x, mask=mask)

        return self.output_head(self.final_norm(x))


def next_token_loss(logits: torch.Tensor, targets: torch.Tensor) -> torch.Tensor:
    vocab_size = logits.size(-1)
    return torch.nn.functional.cross_entropy(logits.reshape(-1, vocab_size), targets.reshape(-1))


def train_step(
    model: MiniTransformer,
    token_ids: torch.Tensor,
    targets: torch.Tensor,
    optimizer: torch.optim.Optimizer,
) -> float:
    optimizer.zero_grad()
    logits = model(token_ids)
    loss = next_token_loss(logits, targets)
    loss.backward()
    optimizer.step()
    return float(loss.item())

