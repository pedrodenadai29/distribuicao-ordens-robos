# Robotic Welding Order Allocation

[Português (Brasil)](README.pt-BR.md) · [Automated checks](https://github.com/pedrodenadai29/distribuicao-ordens-robos/actions) · [Visual portfolio](https://github.com/pedrodenadai29/pedrodenadai29/blob/main/docs/portfolio-previews.md)

## Overview

Python tools for allocating production orders to welding robots, generating daily utilization reports and tracking the historical share of orders assigned to automation. Published inputs are synthetic.

## Features

- Rule-based allocation across nine configured robots, with specific equipment rules and load balancing by accumulated time.
- 528 available minutes per robot per day; retains orders that cannot be allocated.
- Daily workload and idle-time charts and PDF reports; historical trends, seven-report moving average and linear trend.

## Visual demonstration

The scripts generate daily and historical charts locally. A reviewed synthetic report image is not yet included.

## Technology stack

Python, Pandas, Matplotlib, fpdf, pyexcel-ods and pypdf. Local CSV/ODS inputs and PDF/PNG outputs.

## Installation and usage

Python 3.10+ as documented. In a virtual environment, run:

```bash
python -m pip install -r requirements.txt
python Relatorio-das-Ordens-dos-Robos.py
python Grafico-da-Utilizacao-dos-Robos.py
```

The semicolon-delimited parts CSV uses `id;tempo`; the ODS schedule must contain `item`, `Descrição`, `Qt. Ordem` and `Início`. Preserve identifiers as text. Use `ROBOS_CSV`, `ROBOS_ODS`, `ROBOS_DIRETORIO` and `ROBOS_RELATORIOS` to select inputs and output directories. Historical PDFs must include `DD_MM_YYYY` in their names. See the Portuguese documentation for exact output names and the three-business-day scheduling reference.

## Data, security and limitations

The allocation uses configured rules and times, not a live ERP/APS connection or a proof of global optimality. Validate capacity, machine availability and routing rules before operational use. Keep real schedules and reports outside Git. Historical materials removed from the current tree are subject to separate review.

## Project documentation

[Daily allocation](Relatorio-das-Ordens-dos-Robos.py) · [Historical analysis](Grafico-da-Utilizacao-dos-Robos.py) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md)

The original Portuguese documentation is preserved in [README.pt-BR.md](README.pt-BR.md), including additional configuration details and limitations.
