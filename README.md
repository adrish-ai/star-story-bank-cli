# star-story-bank-cli (`starbank`)

[![CI](https://github.com/adrish-ai/star-story-bank-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/adrish-ai/star-story-bank-cli/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-10b981.svg)](LICENSE)

Local-first, Git & Obsidian-friendly **Markdown brag-doc and STAR behavioral story manager** (`starbank`). Stores every career win as a plain `.md` file with YAML frontmatter, ranks stories against prompts via **Okapi BM25**, lints for missing metrics / weak `"we"`-vs-`"I"` ownership / missing trade-offs, and exports clean promo packets.

## Install & Quick Start

```bash
pipx install git+https://github.com/adrish-ai/star-story-bank-cli.git

# Lint your stories against a Senior/Staff behavioral rubric
starbank lint --dir examples/stories

# Search stories with BM25 (or pipe --tsv into fzf!)
starbank search "disagreement with product over launch scope"
starbank search "redis outage" --tsv | fzf

# Export clean promo-packet Markdown
starbank promo-export --dir examples/stories > promo-2026.md
```

## License
MIT · Maintained by [Adrish AI](https://adrish.app)
