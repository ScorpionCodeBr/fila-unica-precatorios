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


class SuperpreferenceBoundaryTests(unittest.TestCase):
    def test_exactly_3x_rpv_has_no_principal_remainder(self):
        q = Queue("E", 2027, RPV)
        q.apresentar("X", "alimentar", 3 * RPV, superpreferente=True)
        ps = q.parcelas()
        self.assertEqual(len(ps), 1)
        self.assertEqual(ps[0].parte, "preferencial")
        self.assertEqual(ps[0].valor_centavos, 3 * RPV)

    def test_one_cent_above_3x_rpv_leaves_one_cent_principal(self):
        q = Queue("E", 2027, RPV)
        q.apresentar("X", "alimentar", 3 * RPV + 1, superpreferente=True)
        ps = {p.parte: p for p in q.parcelas()}
        self.assertEqual(ps["preferencial"].valor_centavos, 3 * RPV)
        self.assertEqual(ps["principal"].valor_centavos, 1)
        self.assertEqual(ps["principal"].seq, ps["preferencial"].seq)

    def test_one_cent_below_3x_rpv_is_all_preferential(self):
        q = Queue("E", 2027, RPV)
        q.apresentar("X", "alimentar", 3 * RPV - 1, superpreferente=True)
        ps = q.parcelas()
        self.assertEqual(len(ps), 1)
        self.assertEqual(ps[0].valor_centavos, 3 * RPV - 1)


class PartialPreteritionTests(unittest.TestCase):
    def test_partial_payment_to_later_parcela_flags_exact_preterited(self):
        q = build()
        v = q.pagar("PREC-002", "principal", 1)  # 1 cent, skipping the pref
        self.assertTrue(v["fura_fila"])
        self.assertEqual(v["preteridos"], ["PREC-003/preferencial"])

    def test_partial_payment_of_first_parcela_is_clean_and_keeps_place(self):
        q = build()
        v = q.pagar("PREC-003", "preferencial", 1)
        self.assertFalse(v["fura_fila"])
        ids = [(p.entry_id, p.parte) for p in q.ordem_pagamento()]
        self.assertEqual(ids[0], ("PREC-003", "preferencial"))


class DoubleAssignmentTests(unittest.TestCase):
    def test_second_assignment_by_same_holder_is_rejected(self):
        q = build()
        dono = q.entries["PREC-002"].titular_token
        q.ceder("PREC-002", "comprador-1", de_token=dono)
        n_events = len(q.events)
        with self.assertRaises(ValueError):
            q.ceder("PREC-002", "comprador-2", de_token=dono)  # dupla cessão
        self.assertEqual(q.entries["PREC-002"].titular_token, "comprador-1")
        self.assertEqual(len(q.events), n_events)  # nothing was logged

    def test_legitimate_resale_chain_is_accepted(self):
        q = build()
        dono = q.entries["PREC-002"].titular_token
        q.ceder("PREC-002", "comprador-1", de_token=dono)
        q.ceder("PREC-002", "comprador-2", de_token="comprador-1")
        self.assertEqual(q.entries["PREC-002"].titular_token, "comprador-2")
        self.assertEqual(q.cessoes_conflitantes(), [])

    def test_forged_conflicting_assignment_in_log_is_detected(self):
        q = build()
        dono = q.entries["PREC-002"].titular_token
        q.ceder("PREC-002", "comprador-1", de_token=dono)
        q._log("CESSAO", "PREC-002",
               {"de": dono, "para": "comprador-2", "seq_fila": 2})
        conflitos = q.cessoes_conflitantes()
        self.assertEqual(len(conflitos), 1)
        self.assertEqual(conflitos[0]["entry"], "PREC-002")
        self.assertEqual(conflitos[0]["esperado"], "comprador-1")


class RectificationTests(unittest.TestCase):
    def test_rectification_appends_and_never_edits_past_events(self):
        q = build()
        hashes_antes = [ev.hash for ev in q.events]
        snap_antes = q.snapshot()
        ev = q.retificar("PREC-001", 950_000, "erro material no valor")
        self.assertEqual(ev.tipo, "RETIFICACAO")
        self.assertEqual(ev.dados["valor_anterior"], 900_000)
        self.assertEqual(ev.dados["ref_evento"], 1)
        self.assertEqual([e.hash for e in q.events[:len(hashes_antes)]],
                         hashes_antes)
        self.assertTrue(q.verify_chain())
        # the anchored snapshot no longer matches the rectified queue,
        # and the rectified queue snapshots consistently on its own
        self.assertFalse(Queue.verificar_snapshot(snap_antes, q.parcelas()))
        self.assertTrue(Queue.verificar_snapshot(q.snapshot(), q.parcelas()))
        ps = {p.parte: p for p in q.parcelas() if p.entry_id == "PREC-001"}
        self.assertEqual(ps["principal"].valor_centavos, 950_000)

    def test_rectification_recomputes_superpreference_split(self):
        q = build()
        q.retificar("PREC-003", 250_000, "valor corrigido para baixo")
        ps = q.parcelas()
        partes = [p for p in ps if p.entry_id == "PREC-003"]
        self.assertEqual(len(partes), 1)  # now entirely within 3x RPV
        self.assertEqual(partes[0].parte, "preferencial")
        self.assertEqual(partes[0].valor_centavos, 250_000)

    def test_rectification_below_amount_already_paid_is_rejected(self):
        q = build()
        q.pagar("PREC-003", "preferencial", 3 * RPV)
        with self.assertRaises(ValueError):
            q.retificar("PREC-003", 100_000, "cortaria parcela já paga")
        self.assertEqual(q.entries["PREC-003"].valor_centavos, 800_000)


class RetroactiveInsertionTests(unittest.TestCase):
    def test_event_inserted_in_the_middle_breaks_the_chain(self):
        q = build()
        from fila_unica.queue import Event
        falso = Event(n=2, tipo="APRESENTACAO", entry_id="PREC-FAKE",
                      dados={"seq": 0}, prev=q.events[0].hash)
        falso.hash = falso.compute()
        q.events.insert(1, falso)
        self.assertFalse(q.verify_chain())

    def test_rewriting_presentation_seq_breaks_snapshot(self):
        q = build()
        snap = q.snapshot()
        q.entries["PREC-004"].seq = 0  # retroactive jump to the front
        self.assertFalse(Queue.verificar_snapshot(snap, q.parcelas()))


if __name__ == "__main__":
    unittest.main()
