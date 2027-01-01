import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from fila_unica.queue import Queue  # noqa: E402

RPV = 100_000


def build() -> Queue:
    q = Queue("ENTE-EXEMPLO", 2027, RPV)
    q.apresentar("PREC-001", "comum", 900_000)
    q.apresentar("PREC-002", "alimentar", 500_000)
    q.apresentar("PREC-003", "alimentar", 800_000, superpreferente=True)
    q.apresentar("PREC-004", "comum", 300_000)
    return q


class LegalOrderTests(unittest.TestCase):
    def test_legal_order_not_fifo(self):
        ids = [(p.entry_id, p.parte) for p in build().ordem_pagamento()]
        # superpreferential parcela first, then alimentar, then common by seq
        self.assertEqual(ids[0], ("PREC-003", "preferencial"))
        self.assertEqual(ids[1], ("PREC-002", "principal"))
        self.assertEqual(ids[2], ("PREC-003", "principal"))
        self.assertEqual(ids[3], ("PREC-001", "principal"))
        self.assertEqual(ids[4], ("PREC-004", "principal"))

    def test_superpreference_capped_at_3x_rpv(self):
        ps = {p.parte: p for p in build().parcelas() if p.entry_id == "PREC-003"}
        self.assertEqual(ps["preferencial"].valor_centavos, 3 * RPV)
        self.assertEqual(ps["principal"].valor_centavos, 800_000 - 3 * RPV)
        # remainder keeps the ORIGINAL presentation seq (does not move)
        self.assertEqual(ps["principal"].seq, ps["preferencial"].seq)

    def test_superpreference_requires_alimentar(self):
        q = Queue("E", 2027, RPV)
        with self.assertRaises(ValueError):
            q.apresentar("X", "comum", 100, superpreferente=True)

    def test_chronology_inside_class(self):
        q = Queue("E", 2027, RPV)
        q.apresentar("A", "comum", 100)
        q.apresentar("B", "comum", 100)
        self.assertEqual([p.entry_id for p in q.ordem_pagamento()], ["A", "B"])


class CessaoTests(unittest.TestCase):
    def test_cessao_changes_holder_not_position(self):
        q = build()
        before = [(p.entry_id, p.parte) for p in q.ordem_pagamento()]
        q.ceder("PREC-002", "novo-titular")
        after = [(p.entry_id, p.parte) for p in q.ordem_pagamento()]
        self.assertEqual(before, after)
        self.assertEqual(q.entries["PREC-002"].titular_token, "novo-titular")


class FuraFilaTests(unittest.TestCase):
    def test_paying_common_first_is_flagged(self):
        v = build().pagar("PREC-004", "principal", 300_000)
        self.assertTrue(v["fura_fila"])
        self.assertIn("PREC-002/principal", v["preteridos"])

    def test_paying_in_order_is_clean(self):
        q = build()
        v = q.pagar("PREC-003", "preferencial", 3 * RPV)
        self.assertFalse(v["fura_fila"])

    def test_partial_superpreferential_payment_keeps_remainder_place(self):
        q = build()
        q.pagar("PREC-003", "preferencial", 100_000)
        ids = [(p.entry_id, p.parte) for p in q.ordem_pagamento()]
        self.assertEqual(ids[0], ("PREC-003", "preferencial"))  # still first, partial
        self.assertIn(("PREC-003", "principal"), ids)


class CommitmentTests(unittest.TestCase):
    def test_position_proof_verifies(self):
        q = build()
        prova = q.prova_posicao("PREC-001")
        self.assertTrue(Queue.verificar_prova(prova))
        self.assertEqual(prova["posicao_na_ordem"], 4)

    def test_reorder_breaks_snapshot(self):
        q = build()
        snap = q.snapshot()
        ps = copy.deepcopy(q.parcelas())
        ps[0], ps[3] = ps[3], ps[0]
        self.assertFalse(Queue.verificar_snapshot(snap, ps))

    def test_retroactive_insertion_breaks_snapshot(self):
        q = build()
        snap = q.snapshot()
        q.apresentar("PREC-999", "alimentar", 1)
        self.assertFalse(Queue.verificar_snapshot(snap, q.parcelas()))

    def test_value_change_breaks_snapshot(self):
        q = build()
        snap = q.snapshot()
        ps = copy.deepcopy(q.parcelas())
        ps[0].valor_centavos += 1
        self.assertFalse(Queue.verificar_snapshot(snap, ps))

    def test_event_chain_detects_tampering(self):
        q = build()
        self.assertTrue(q.verify_chain())
        q.events[1].dados["valor"] = 1  # rewrite history
        self.assertFalse(q.verify_chain())

    def test_duplicate_entry_rejected(self):
        q = build()
        with self.assertRaises(ValueError):
            q.apresentar("PREC-001", "comum", 1)


if __name__ == "__main__":
    unittest.main()
