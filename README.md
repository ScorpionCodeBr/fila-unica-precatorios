# One Queue for Precatórios (Fila Única de Precatórios)

**A queue no one can silently jump.**

A proposal to make Brazil's constitutional precatório payment order (Federal Constitution, art. 100) **verifiable by any citizen**: an append-only event registry, Merkle commitments over the queue sorted by the legal key — super-preference, alimentary, common — and periodic public anchors beyond the reach of whoever operates the list.

- 📄 Paper: [EN](docs/paper.md) · [PT](docs/paper.pt-BR.md) · [ES](docs/paper.es.md)
- 🌐 Site: https://scorpioncodebr.github.io/fila-unica-precatorios/
- 🧪 Prototype (demonstration, pure Python): `src/fila_unica/` — legal queue, position proof, queue-jumping and tamper detection. Tests: `tests/test_queue.py`.

```bash
PYTHONPATH=src python -m fila_unica.demo
python -m unittest discover -s tests
```

**The model in one sentence:** not a new blockchain — it is the list the court already keeps, sealed by hash-chaining and by a Merkle root published outside the court; changing any position after the anchor breaks verification, and paying out of order shows up as preterition detectable the same day.

Honest limits: the system protects the **order**, not the pace — caps, deadlines and indices remain political decisions (EC 136/2025). It creates no money, prevents no new amendment and replaces no court. See the paper, §6.

*Open proposal: any court, body, institution or person may apply and implement it, without authorization. Demonstration with fictitious data; no real data.*
