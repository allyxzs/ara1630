<p align="center"><img src="assets/demo.gif" alt="ARA 1630 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1630 logo" width="120"></p>

# ARA 1630 — Caderno de Ciência do Solo

**pH, matéria orgânica e argila — horizontes lidos camada a camada.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1630/actions/workflows/ci.yml/badge.svg)

## O que faz

ARA 1630 registra amostras de experimentos de solo: pH, matéria orgânica e percentual de argila, um índice transparente de condição do solo, classes de acidez e as melhores e piores amostras.

- soil horizon layers — dark premium dashboard, glass cards, neon accent #fb923c
- Inputs: pH, Matéria orgânica, Argila
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interface

![ARA 1630](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1630 demo
./bin/ara1630 samples exemplo/exemplo.json
./bin/ara1630 grafico assets/grafico.svg
./bin/ara1630 serve   # http://127.0.0.1:16300
make check
```

## Demo determinística

```text
ARA 1630 — Caderno de Ciência do Solo (demo, 2026-12-18)
- Garden bed             85.40       rico
- Clay patch             53.75       precisa cuidado
- Forest floor           72.40       trabalhável
- Sandy corner           78.00       trabalhável
- Compost mix            95.00       rico
5 registros · média 76.91 · maior Compost mix · menor Clay patch
```

## Exemplo de entrada

[`exemplo/exemplo.json`](exemplo/exemplo.json) — Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1630","porta":16300}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/samples` | analyze `{"items":[...]}` |

## Testes

```bash
make check
```

## Privacidade

Roda só em 127.0.0.1; seus dados nunca saem desta máquina. Sem telemetria, sem CDN, sem contas.

## Limites honestos

Caderno de experimentos — o índice é uma heurística transparente, não uma análise laboratorial de solo nem recomendação agronômica.

MIT · Copyright (c) 2026 allyxzs
