<p align="center"><img src="assets/banner.svg" alt="Text Deduplicator" width="100%"></p>

# Text Deduplicator

> Find exact and near-duplicate text blocks locally with explainable similarity scores.

[![CI](https://github.com/zchstime/text-deduplicator/actions/workflows/ci.yml/badge.svg)](https://github.com/zchstime/text-deduplicator/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.11%2B-3776AB)](pyproject.toml) [![Dependencies](https://img.shields.io/badge/runtime_dependencies-0-16a34a)](pyproject.toml) [![MIT](https://img.shields.io/badge/license-MIT-f59e0b)](LICENSE)

Text Deduplicator is a compact, privacy-friendly command-line utility built around one recurring workflow. It runs without an account or API key, keeps its decisions inspectable, and produces portable output you can use immediately.

## Why it is useful

Find exact and near-duplicate text blocks locally with explainable similarity scores. Instead of hiding simple analysis behind a hosted service, it keeps data local and shows the evidence behind every recommendation.

## Highlights

- Exact and near-duplicate groups
- Token-set similarity
- Configurable block splitting
- Privacy-safe local processing
- Zero third-party runtime dependencies

## Quick start

```bash
git clone https://github.com/zchstime/text-deduplicator.git
cd text-deduplicator
python -m pip install -e .

text-dedupe examples/notes.txt --threshold 0.75
```

Use the synthetic [`examples/`](examples/) data for a safe first run. Run `text-dedupe --help` for the complete command reference.

## Compare Markdown sections

```bash
text-dedupe notes.md --markdown --json
```

By default, blank lines separate blocks. With `--markdown`, a heading
(`#` through `######`) starts a block that includes the heading and all
paragraphs up to the next heading, regardless of level. Nonempty introductory
text forms its own block. Heading-like lines in backtick or tilde fences
stay in the block. Underlined (Setext) headings are not separators.

The report gives each matching pair's starting line numbers (one-based).
In JSON, `a` and `b` are still block numbers; `a_line` and `b_line` point
back to the source file.

## Design

```text
local input → deterministic analysis → cited findings → portable report
```

The default workflow performs no network requests and does not silently modify source data. The implementation is deliberately small enough to audit, teach from, and extend.

## Test

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

GitHub Actions tests Python 3.11, 3.12, and 3.13.

## Roadmap

- Additional import and export formats
- More community-provided edge-case fixtures
- Stable machine-readable report schemas
- Optional plugin hooks while keeping the core dependency-free

If this tool saves you time, **star the repository** and share the workflow you want next. Contributions are welcome—start with the open `good first issue`.

## Community and security

See [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and [SECURITY.md](SECURITY.md). Never put private data or real credentials in an issue.

## License

[MIT](LICENSE) © 2026 zchstime
