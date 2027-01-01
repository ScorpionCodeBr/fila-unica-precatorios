# Fila Única de Precatórios

**Uma fila que ninguém consegue furar em silêncio.**

Proposta para tornar a ordem constitucional de pagamento de precatórios (CF, art. 100) **verificável por qualquer cidadão**: registro de eventos apenas-acrescentável (append-only), compromissos de Merkle sobre a fila ordenada pela chave jurídica — superpreferência, alimentares, comuns — e âncoras públicas periódicas fora do alcance de quem opera a lista.

- 📄 Paper: [PT](docs/paper.pt-BR.md) · [EN](docs/paper.md) · [ES](docs/paper.es.md)
- 🌐 Site: https://scorpioncodebr.github.io/fila-unica-precatorios/
- 🧪 Protótipo (demonstração, Python puro): `src/fila_unica/` — fila legal, prova de posição, detecção de fura-fila e de adulteração. Testes: `tests/test_queue.py`.

```bash
PYTHONPATH=src python -m fila_unica.demo
python -m unittest discover -s tests
```

**O modelo em uma frase:** não é uma blockchain nova — é a lista que o tribunal já mantém, selada por hashes encadeados e por uma raiz de Merkle publicada fora do tribunal; mudar qualquer posição depois da âncora quebra a verificação, e pagar fora da ordem aparece como preterição detectável no mesmo dia.

Limites honestos: o sistema protege a **ordem**, não o ritmo — tetos, prazos e índices continuam decisões políticas (EC 136/2025). Não cria dinheiro, não impede nova emenda e não substitui o Judiciário. Detalhes no paper, § 6.

*Proposta aberta: qualquer tribunal, órgão, instituição ou pessoa pode aplicar e implementar, sem autorização. Demonstração com dados fictícios; nenhum dado real.*
