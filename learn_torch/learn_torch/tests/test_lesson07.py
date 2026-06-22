from __future__ import annotations

import unittest

import torch
import torch.nn.functional as F

from tests.helpers import load_lesson


class Lesson07Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.lesson = load_lesson("lesson07")
        torch.manual_seed(0)

    def test_mini_transformer_forward_shape(self) -> None:
        model = self.lesson.MiniTransformer(
            vocab_size=11,
            max_seq_len=5,
            embed_dim=12,
            hidden_dim=24,
            num_heads=3,
            num_layers=2,
        )
        token_ids = torch.tensor([[0, 1, 2, 3, 4], [5, 6, 7, 8, 9]])
        logits = model(token_ids)
        self.assertEqual(logits.shape, (2, 5, 11))

    def test_next_token_loss_matches_torch(self) -> None:
        logits = torch.randn(2, 4, 6)
        targets = torch.tensor([[1, 2, 3, 4], [0, 5, 4, 3]])
        actual = self.lesson.next_token_loss(logits, targets)
        expected = F.cross_entropy(logits.reshape(-1, 6), targets.reshape(-1))
        torch.testing.assert_close(actual, expected)

    def test_train_step_updates_parameters(self) -> None:
        model = self.lesson.MiniTransformer(
            vocab_size=7,
            max_seq_len=4,
            embed_dim=8,
            hidden_dim=16,
            num_heads=2,
            num_layers=1,
        )
        optimizer = torch.optim.SGD(model.parameters(), lr=0.05)
        token_ids = torch.tensor([[0, 1, 2, 3], [1, 2, 3, 4]])
        targets = torch.tensor([[1, 2, 3, 4], [2, 3, 4, 5]])
        before = model.output_head.weight.detach().clone()
        loss = self.lesson.train_step(model, token_ids, targets, optimizer)
        after = model.output_head.weight.detach()
        self.assertGreater(loss, 0.0)
        self.assertFalse(torch.equal(before, after))


if __name__ == "__main__":
    unittest.main()
