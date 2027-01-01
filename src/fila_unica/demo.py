"""Runnable demonstration: build a queue, anchor a snapshot, try to jump it.

Run:  PYTHONPATH=src python -m fila_unica.demo
All names/values are fictitious. This is a DEMONSTRATION, not a real system.
"""
from __future__ import annotations

import copy

from .queue import Queue

RPV = 100_000  # fictitious small-value limit: R$ 1.000,00 in centavos


def build() -> Queue:
    q = Queue(ente="ENTE-EXEMPLO", exercicio=2027, rpv_limit_centavos=RPV)
    q.apresentar("PREC-001", "comum", 900_000)                       # oldest, common
    q.apresentar("PREC-002", "alimentar", 500_000)                   # alimentar
    q.apresentar("PREC-003", "alimentar", 800_000, superpreferente=True)  # 60+
    q.apresentar("PREC-004", "comum", 300_000)
    return q


def main() -> None:
    q = build()
    print("Ordem legal de pagamento (CF art. 100):")
    for i, p in enumerate(q.ordem_pagamento(), 1):
        print(f"  {i}. {p.entry_id}/{p.parte} classe={p.classe} "
              f"seq={p.seq} aberta=R$ {p.aberta/100:,.2f}")
    snap = q.snapshot()
    print(f"\nSnapshot ancorado: root={snap['merkle_root'][:16]}… "
          f"eventos={snap['eventos']} cadeia íntegra={q.verify_chain()}")

    prova = q.prova_posicao("PREC-001")
    print(f"Prova de posição PREC-001: posição {prova['posicao_na_ordem']} "
          f"de {prova['total_parcelas']} — válida={Queue.verificar_prova(prova)}")

    print("\nTentativa de fura-fila: pagar PREC-004 (comum) antes dos alimentares…")
    v = q.pagar("PREC-004", "principal", 300_000)
    print(f"  veredito: fura_fila={v['fura_fila']} preteridos={v['preteridos']}")

    print("\nCessão de PREC-002: titular muda, posição não…")
    antes = [f"{p.entry_id}/{p.parte}" for p in q.ordem_pagamento()]
    q.ceder("PREC-002", "token-cessionario-exemplo")
    depois = [f"{p.entry_id}/{p.parte}" for p in q.ordem_pagamento()]
    print(f"  ordem inalterada={antes == depois}")

    print("\nAdulteração: reescrever a fila (trocar valores) e conferir contra a âncora…")
    adulterada = copy.deepcopy(q.parcelas())
    adulterada[0].valor_centavos = 1
    print(f"  snapshot original ainda verifica a fila adulterada? "
          f"{Queue.verificar_snapshot(snap, adulterada)} (esperado: False)")
    print(f"  snapshot verifica a fila verdadeira? "
          f"{Queue.verificar_snapshot(snap, q.parcelas())} (esperado: True)")


if __name__ == "__main__":
    main()
