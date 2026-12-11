# OSINT Investigation Simulator

A Python command-line tool that simulates an open-source intelligence investigation workflow for tracing digital identities.

## Overview

This project demonstrates a structured OSINT investigation process through code. It collects indicators, correlates entities, and generates a professional investigation report.

**Educational use only. All data is simulated.**

## Features

- Case management with unique case IDs
- Username and email entity tracking
- Simulated username correlation across platforms
- Basic entity relationship linking
- Automated Markdown report generation
- JSON case export

## Requirements

- Python 3.8+
- No external dependencies

## Installation

```bash
git clone https://github.com/udhayshaji123/osint-investigation-sim.git
cd osint-investigation-sim
```

## Usage

Run the simulation:

```bash
python src/investigator.py
```

This will:
1. Create a new investigation case
2. Add sample indicators
3. Perform username correlation
4. Generate relationships
5. Write a report to `reports/investigation_report.md`
6. Save case data to `data/case.json`

## Project Structure

```
osint-investigation-sim/
├── src/
│   └── investigator.py      # Main investigation engine
├── reports/                 # Generated reports
├── data/                    # Case data (JSON)
├── README.md
└── LICENSE
```

## Resume Description Example

Developed a Python-based OSINT investigation simulator that correlates usernames and email addresses, maps entity relationships, and generates structured investigation reports.

## Disclaimer

This tool uses fictional data for educational and portfolio purposes. It does not perform real-world scanning or access external services.

## License

MIT
