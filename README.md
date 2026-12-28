# STAR Story Bank CLI

[![License: MIT](https://img.shields.io/badge/License-MIT-10b981.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)

A local, offline CLI for managing your personal **STAR Behavioral Story Bank** (`Situation · Task · Action · Result`). Capture your best real work stories once, automatically extract quantified impact metrics (`%`, `$`, `ms`, `x`), search instantly by competency tag (`ownership`, `conflict`, `ambiguity`, `scale`), and export a clean Markdown prep sheet before any interview loop.

> Built by **[Adrish AI](https://adrish.app)** — the native macOS & Windows real-time interview agent featuring voice-built career memory across rounds, live answer steering, and full-screen share privacy.

## Quick Start

```bash
git clone https://github.com/Adrish-ai/star-story-bank-cli.git
cd star-story-bank-cli

# Add a story
python3 star_bank.py add \
  --title "Zero-downtime DB migration" \
  --tags "ownership,scale,latency" \
  --situation "Legacy Postgres hit 90% CPU at peak." \
  --task "Migrate 120M rows with zero downtime." \
  --action "Built dual-write pipeline with shadow read verification." \
  --result "Cut p99 latency by 58% and saved $14k/month."

# Match a behavioral prompt
python3 star_bank.py match "Tell me about a high-stakes ownership migration"

# Export clean Markdown prep sheet
python3 star_bank.py export > my_prep_sheet.md
```

## Run Tests

```bash
python3 -m unittest discover -v
```

## Related Resources
- **[Adrish AI](https://adrish.app)** — Invisible real-time interview agent for macOS & Windows.
- **[Interview WPM & STAR Pacing CLI](https://github.com/Adrish-ai/interview-wpm-pacing-cli)**
- **[Compare 2027 AI Interview Tools](https://adrish.app/compare)**

## License
MIT © [Adrish AI](https://adrish.app)
