"""Verifiable precatório queue — core model (DEMONSTRATION).

Implements the *legal* payment order of CF art. 100, not a naive FIFO:

  class 0 — superpreferência: alimentar credit whose holder is 60+, has a
            serious illness or is a person with disability (art. 100, §2),
            up to 3x the small-value (RPV) limit; the remainder keeps the
            entry's original chronological place in its nature class
            (cf. Resolução CNJ 303/2019: partial superpreferential payment
            does not move the entry).
  class 1 — alimentar credits (art. 100, §1).
  class 2 — common (comum) credits.

Inside a class: chronological order of presentation (the moment the
ofício precatório is received by the tribunal — Resolução CNJ 303/2019).

RPVs (art. 100, §3) are a separate track and are NOT modelled here.

Every state change is an event in a hash-chained, append-only log.
A snapshot commits (ente, exercício) -> Merkle root over the parcelas in
payment order + head of the event chain. Anyone holding an older anchored
root can detect any later rewriting: insertion, removal, reordering or
value change all change the root / break the chain.

Public leaves carry NO personal data: the creditor is a pseudonymous
token (hash). Names/CPF stay in the tribunal's internal systems (LGPD).
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field

from .merkle import inclusion_proof, merkle_root, verify_inclusion

SUPERPREFERENCIA, ALIMENTAR, COMUM = 0, 1, 2


def _canon(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


@dataclass
class Entry:
    entry_id: str            # public, pseudonymous (e.g. hash of process no.)
    ente: str                # debtor entity (União/Estado/Município code)
    exercicio: int           # budget year the precatório belongs to
    natureza: str            # "alimentar" | "comum"
    superpreferente: bool    # holder qualifies under art. 100, §2
    valor_centavos: int
    seq: int                 # presentation sequence (tribunal receipt order)
    titular_token: str       # pseudonymous holder token; changes on cessão


@dataclass
class Parcela:
    entry_id: str
    parte: str               # "preferencial" | "principal"
    classe: int
    seq: int
    valor_centavos: int
    pago_centavos: int = 0

    @property
    def aberta(self) -> int:
        return self.valor_centavos - self.pago_centavos

    def leaf(self) -> bytes:
        return _canon({
            "entry": self.entry_id, "parte": self.parte,
            "classe": self.classe, "seq": self.seq,
            "valor": self.valor_centavos,
        })


@dataclass
class Event:
    n: int
    tipo: str                # APRESENTACAO|PREFERENCIA|CESSAO|PAGAMENTO|RETIFICACAO
    entry_id: str
    dados: dict
    prev: str
    hash: str = ""

    def compute(self) -> str:
        return _sha(_canon({"n": self.n, "tipo": self.tipo,
                            "entry": self.entry_id, "dados": self.dados,
                            "prev": self.prev}))


class Queue:
    def __init__(self, ente: str, exercicio: int, rpv_limit_centavos: int):
        self.ente = ente
        self.exercicio = exercicio
        self.rpv_limit = rpv_limit_centavos
        self.entries: dict[str, Entry] = {}
        self.events: list[Event] = []
        self._last_seq = 0

    # ---- event log -----------------------------------------------------
    def _log(self, tipo: str, entry_id: str, dados: dict) -> Event:
        prev = self.events[-1].hash if self.events else "GENESIS"
        ev = Event(n=len(self.events) + 1, tipo=tipo, entry_id=entry_id,
                   dados=dados, prev=prev)
        ev.hash = ev.compute()
        self.events.append(ev)
        return ev

    def verify_chain(self) -> bool:
        prev = "GENESIS"
        for ev in self.events:
            if ev.prev != prev or ev.hash != ev.compute():
                return False
            prev = ev.hash
        return True

    # ---- intake --------------------------------------------------------
    def apresentar(self, entry_id: str, natureza: str, valor_centavos: int,
                   superpreferente: bool = False,
                   titular_token: str = "") -> Entry:
        """Register a precatório. The presentation sequence only grows:
        there is no API to insert 'in the past'. A rewritten history would
        change every later event hash and the anchored Merkle root."""
        if entry_id in self.entries:
            raise ValueError("duplicate entry")
        if natureza not in ("alimentar", "comum"):
            raise ValueError("natureza must be alimentar|comum")
        if superpreferente and natureza != "alimentar":
            raise ValueError("superpreferência only applies to alimentar (CF art. 100, §2)")
        if valor_centavos <= 0:
            raise ValueError("valor must be positive")
        self._last_seq += 1
        e = Entry(entry_id=entry_id, ente=self.ente, exercicio=self.exercicio,
                  natureza=natureza, superpreferente=superpreferente,
                  valor_centavos=valor_centavos, seq=self._last_seq,
                  titular_token=titular_token or _sha(entry_id.encode())[:16])
        self.entries[entry_id] = e
        self._log("APRESENTACAO", entry_id,
                  {"seq": e.seq, "natureza": natureza, "valor": valor_centavos,
                   "superpreferente": superpreferente})
        if superpreferente:
            self._log("PREFERENCIA", entry_id,
                      {"fundamento": "CF art. 100, §2",
                       "teto_centavos": 3 * self.rpv_limit})
        return e

    def ceder(self, entry_id: str, novo_titular_token: str,
              de_token: str | None = None) -> None:
        """Cessão (CF art. 100, §§13-14): changes the holder, NEVER the
        position. Takes effect in this model only as a logged event —
        mirroring the legal rule that it only produces effects after
        communication to the tribunal and the debtor entity.

        Double assignment (dupla cessão): if the caller names the cedent
        (`de_token`) and it is not the CURRENT holder, the assignment is
        rejected and nothing is logged — the same credit cannot be sold
        twice by the same holder. A conflicting assignment forged into a
        copied log is detectable with `cessoes_conflitantes()`."""
        e = self.entries[entry_id]
        old = e.titular_token
        if de_token is not None and de_token != old:
            raise ValueError(
                "conflicting assignment: cedent is not the current holder")
        e.titular_token = novo_titular_token
        self._log("CESSAO", entry_id,
                  {"de": old, "para": novo_titular_token, "seq_fila": e.seq})

    def cessoes_conflitantes(self) -> list[dict]:
        """Scan the log for double assignments: a CESSAO whose `de` is not
        the holder produced by the previous CESSAO of the same entry.
        Returns one dict per conflicting event (empty = no conflict)."""
        ultimo_para: dict[str, str] = {}
        conflitos: list[dict] = []
        for ev in self.events:
            if ev.tipo != "CESSAO":
                continue
            esperado = ultimo_para.get(ev.entry_id)
            if esperado is not None and ev.dados.get("de") != esperado:
                conflitos.append({"evento": ev.n, "entry": ev.entry_id,
                                    "de": ev.dados.get("de"),
                                    "esperado": esperado})
            ultimo_para[ev.entry_id] = ev.dados.get("para")
        return conflitos

    def retificar(self, entry_id: str, novo_valor_centavos: int,
                  fundamento: str) -> Event:
        """Rectification (RETIFICACAO): corrects an entry's value by
        APPENDING an event that references the original APRESENTACAO
        event — past events are never edited, so their hashes (and any
        anchored chain head covering them) stay exactly as published.
        The corrected value re-derives the parcelas (including the 3x RPV
        superpreference split) and therefore changes the NEXT snapshot;
        it can never silently rewrite an already anchored one. A
        rectification may not reduce a parcela below what was already
        paid on it."""
        e = self.entries[entry_id]
        if novo_valor_centavos <= 0:
            raise ValueError("valor must be positive")
        if novo_valor_centavos == e.valor_centavos:
            raise ValueError("rectification must change the value")
        pagos = self._pagamentos_por_parcela()
        pref_nova = (min(novo_valor_centavos, 3 * self.rpv_limit)
                     if e.superpreferente else 0)
        limites = {"preferencial": pref_nova,
                   "principal": novo_valor_centavos - pref_nova
                   if e.superpreferente else novo_valor_centavos}
        for parte, limite in limites.items():
            if pagos.get((entry_id, parte), 0) > limite:
                raise ValueError(
                    "rectification would cut a parcela below the amount "
                    "already paid on it")
        ref = next(ev.n for ev in self.events
                   if ev.tipo == "APRESENTACAO" and ev.entry_id == entry_id)
        anterior = e.valor_centavos
        e.valor_centavos = novo_valor_centavos
        return self._log("RETIFICACAO", entry_id,
                         {"valor_anterior": anterior,
                          "valor_novo": novo_valor_centavos,
                          "fundamento": fundamento, "ref_evento": ref})

    # ---- legal payment order ------------------------------------------
    def parcelas(self) -> list[Parcela]:
        out: list[Parcela] = []
        pagos = self._pagamentos_por_parcela()
        for e in self.entries.values():
            if e.superpreferente:
                pref = min(e.valor_centavos, 3 * self.rpv_limit)
                out.append(Parcela(e.entry_id, "preferencial", SUPERPREFERENCIA,
                                   e.seq, pref, pagos.get((e.entry_id, "preferencial"), 0)))
                resto = e.valor_centavos - pref
                if resto > 0:
                    out.append(Parcela(e.entry_id, "principal", ALIMENTAR,
                                       e.seq, resto, pagos.get((e.entry_id, "principal"), 0)))
            else:
                classe = ALIMENTAR if e.natureza == "alimentar" else COMUM
                out.append(Parcela(e.entry_id, "principal", classe, e.seq,
                                   e.valor_centavos, pagos.get((e.entry_id, "principal"), 0)))
        out.sort(key=lambda p: (p.classe, p.seq, 0 if p.parte == "preferencial" else 1))
        return out

    def _pagamentos_por_parcela(self) -> dict[tuple[str, str], int]:
        acc: dict[tuple[str, str], int] = {}
        for ev in self.events:
            if ev.tipo == "PAGAMENTO":
                k = (ev.entry_id, ev.dados["parte"])
                acc[k] = acc.get(k, 0) + ev.dados["valor_centavos"]
        return acc

    def ordem_pagamento(self) -> list[Parcela]:
        return [p for p in self.parcelas() if p.aberta > 0]

    # ---- payment with fura-fila detection ------------------------------
    def pagar(self, entry_id: str, parte: str, valor_centavos: int) -> dict:
        """Pay a parcela. Returns a verdict: if any earlier parcela in the
        legal order is still open, this payment is a FURA-FILA (preterition,
        CF art. 100, §6) unless it is itself that earliest parcela."""
        ordem = self.ordem_pagamento()
        alvo = None
        for p in ordem:
            if p.entry_id == entry_id and p.parte == parte:
                alvo = p
                break
        if alvo is None:
            raise ValueError("no open parcela for this entry/parte")
        if valor_centavos <= 0 or valor_centavos > alvo.aberta:
            raise ValueError("valor outside open amount")
        preteridos = [f"{p.entry_id}/{p.parte}" for p in ordem
                      if p is not alvo and ordem.index(p) < ordem.index(alvo)]
        verdict = {"fura_fila": bool(preteridos), "preteridos": preteridos}
        self._log("PAGAMENTO", entry_id,
                  {"parte": parte, "valor_centavos": valor_centavos,
                   "fura_fila": verdict["fura_fila"]})
        return verdict

    # ---- commitments & proofs ------------------------------------------
    def snapshot(self) -> dict:
        ps = self.parcelas()
        root = merkle_root([p.leaf() for p in ps]).hex()
        return {
            "ente": self.ente, "exercicio": self.exercicio,
            "parcelas": len(ps),
            "merkle_root": root,
            "chain_head": self.events[-1].hash if self.events else "GENESIS",
            "eventos": len(self.events),
        }

    @staticmethod
    def verificar_snapshot(snapshot: dict, parcelas: list[Parcela]) -> bool:
        root = merkle_root([p.leaf() for p in parcelas]).hex()
        return root == snapshot["merkle_root"] and len(parcelas) == snapshot["parcelas"]

    def prova_posicao(self, entry_id: str, parte: str = "principal") -> dict:
        """Creditor-facing proof: my position in the legal order, plus a
        Merkle inclusion proof checkable against the public anchored root."""
        ps = self.parcelas()
        leaves = [p.leaf() for p in ps]
        for i, p in enumerate(ps):
            if p.entry_id == entry_id and p.parte == parte:
                return {
                    "entry": entry_id, "parte": parte,
                    "posicao_na_ordem": i + 1, "total_parcelas": len(ps),
                    "classe": p.classe, "seq_apresentacao": p.seq,
                    "merkle_root": merkle_root(leaves).hex(),
                    "prova": [(h.hex(), s) for h, s in inclusion_proof(leaves, i)],
                    "_index": i, "_leaf": leaves[i],
                }
        raise KeyError(entry_id)

    @staticmethod
    def verificar_prova(prova: dict) -> bool:
        pr = [(bytes.fromhex(h), s) for h, s in prova["prova"]]
        return verify_inclusion(prova["_leaf"], prova["_index"], pr,
                                bytes.fromhex(prova["merkle_root"]))
