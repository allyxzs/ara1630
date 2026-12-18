<p align="center"><img src="assets/demo.gif" alt="ARA 1630 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1630 logo" width="120"></p>

# ARA 1630 — Cuaderno de Ciencia del Suelo

**pH, materia orgánica y arcilla — horizontes leídos capa a capa.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1630/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1630 registra muestras de experimentos de suelo: pH, materia orgánica y porcentaje de arcilla, un índice transparente de condición del suelo, clases de acidez y las mejores y peores muestras.

- soil horizon layers — dark premium dashboard, glass cards, neon accent #fb923c
- Inputs: pH, Materia orgánica, Arcilla
- Trilingual interface EN (default) / PT / ES with saved preference
- CLI + local JSON API, deterministic offline demo, chart SVG from the code itself

## Interfaz

![ARA 1630](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1630 demo
./bin/ara1630 samples exemplo/exemplo.json
./bin/ara1630 grafico assets/grafico.svg
./bin/ara1630 serve   # http://127.0.0.1:16300
make check
```

## Demo determinista

```text
ARA 1630 — Cuaderno de Ciencia del Suelo (demo, 2026-12-18)
- Garden bed             85.40       rico
- Clay patch             53.75       necesita cuidado
- Forest floor           72.40       trabajable
- Sandy corner           78.00       trabajable
- Compost mix            95.00       rico
5 registros · promedio 76.91 · mayor Compost mix · menor Clay patch
```

## Ejemplo de entrada

[`exemplo/exemplo.json`](exemplo/exemplo.json) — Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1630","porta":16300}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/samples` | analyze `{"items":[...]}` |

## Pruebas

```bash
make check
```

## Privacidad

Se ejecuta solo en 127.0.0.1; tus datos nunca salen de esta máquina. Sin telemetría, sin CDN, sin cuentas.

## Límites honestos

Cuaderno de experimentos — el índice es una heurística transparente, no un análisis de laboratorio de suelo ni una recomendación agronómica.

MIT · Copyright (c) 2026 allyxzs
