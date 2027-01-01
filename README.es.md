# Fila Única de Precatórios

**Una fila que nadie puede saltarse en silencio.**

Propuesta para hacer **verificable por cualquier ciudadano** el orden constitucional de pago de los precatórios en Brasil (Constitución Federal, art. 100): registro de eventos solo-adicionable (append-only), compromisos de Merkle sobre la fila ordenada por la clave jurídica — superpreferencia, alimentarios, comunes — y anclas públicas periódicas fuera del alcance de quien opera la lista.

- 📄 Paper: [ES](docs/paper.es.md) · [PT](docs/paper.pt-BR.md) · [EN](docs/paper.md)
- 🌐 Sitio: https://scorpioncodebr.github.io/fila-unica-precatorios/
- 🧪 Prototipo (demostración, Python puro): `src/fila_unica/` — fila legal, prueba de posición, detección de salto de fila y de adulteración. Tests: `tests/test_queue.py`.

```bash
PYTHONPATH=src python -m fila_unica.demo
python -m unittest discover -s tests
```

**El modelo en una frase:** no es una blockchain nueva — es la lista que el tribunal ya mantiene, sellada por hashes encadenados y por una raíz de Merkle publicada fuera del tribunal; cambiar cualquier posición después del ancla rompe la verificación, y pagar fuera del orden aparece como preterición detectable el mismo día.

Límites honestos: el sistema protege el **orden**, no el ritmo — techos, plazos e índices siguen siendo decisiones políticas (EC 136/2025). No crea dinero, no impide una nueva enmienda y no sustituye al Poder Judicial. Detalles en el paper, §6.

*Propuesta abierta: cualquier tribunal, órgano, institución o persona puede aplicarla e implementarla, sin autorización. Demostración con datos ficticios; ningún dato real.*
