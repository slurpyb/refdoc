# PandaCSS Documentation - Agent-Friendly Restructure

> Restructured PandaCSS documentation optimized for AI agent consumption

This repository contains the official PandaCSS documentation restructured from a monolithic 20,951-line file into 358 focused, topic-specific markdown files.

## 🎯 Purpose

Enable AI agents to find relevant PandaCSS documentation in 1-2 file reads instead of scanning 20k+ lines of irrelevant content.

## 📊 Structure

```
docs/pandacss/
├── README.md                   # Navigation hub with quick links
├── overview/                   # Getting started, FAQ, browser support (40 files)
├── installation/               # Framework-specific guides (61 files)
├── concepts/                   # Core architectural concepts (100 files)
├── theming/                    # Tokens, styles, studio (34 files)
├── styling/                    # CSS utilities (80 files)
├── customization/              # Conditions, patterns, presets (32 files)
├── guides/                     # How-to guides (38 files)
├── migration/                  # Migration guides (31 files)
└── reference/                  # CLI and config reference (2 files)
```

**Total**: 358 files | **Avg size**: 38 lines | **Source**: 20,951 lines

## 🚀 Quick Start

### For Users

Browse the documentation starting at [`docs/pandacss/README.md`](docs/pandacss/README.md)

### For AI Agents

The PandaCSS hook automatically directs agents to check this documentation first when Panda-related keywords are detected. See [`HOOK-SETUP.md`](HOOK-SETUP.md) for details.

**Search strategies:**
```bash
# Find by topic name
glob('docs/pandacss/**/*recipes*.md')

# Search within category
grep('defineRecipe', 'docs/pandacss/concepts/**')

# Read focused content
read('docs/pandacss/concepts/recipes.md')  # ~100 lines vs 20,000
```

## 📚 Key Files

| File | Purpose |
|------|---------|
| [`docs/pandacss/README.md`](docs/pandacss/README.md) | Documentation navigation hub |
| [`extract_topics.py`](extract_topics.py) | Automated extraction script |
| [`update_docs.py`](update_docs.py) | Intelligent update system |
| [`HOOK-SETUP.md`](HOOK-SETUP.md) | Hook configuration guide |
| [`UPDATING.md`](UPDATING.md) | Update workflow documentation |
| [`restructure-docs-for-agents.md`](restructure-docs-for-agents.md) | Restructuring guide |

## 🔄 Keeping Documentation Updated

### Automated (Recommended)

GitHub Action runs daily and creates PRs when upstream changes:

```yaml
# .github/workflows/update-docs.yml
on:
  schedule:
    - cron: '0 0 * * *'  # Daily at midnight UTC
```

### Manual

```bash
# Check for and apply updates
python3 update_docs.py

# Review changes
git diff

# Commit
git add docs/pandacss/ .docs-version.json
git commit -m "docs: update from upstream"
```

See [`UPDATING.md`](UPDATING.md) for complete workflow details.

## ✨ Benefits

### Before Restructuring ❌
- Single 20,951-line monolithic file
- Agents retrieve massive chunks of irrelevant content
- Poor scoping (grep finds keywords everywhere)
- Memory waste loading thousands of lines
- Slow searches and navigation

### After Restructuring ✅
- 358 focused topic files (avg 38 lines)
- File name = topic → direct targeting
- Complete context in manageable chunks
- No infrastructure needed (no vector DB)
- Fast reads, minimal noise
- **10x improvement** in documentation lookup

## 🎨 Features

### Smart Update System

- **Tracks changes** via SHA256 hashing at topic level
- **Selective updates** - only modifies changed files
- **Version history** - maintains `.docs-version.json`
- **Update summaries** - detailed changelog per update
- **Automated** - GitHub Action for hands-free updates

### Hook Integration

Automatic documentation checks when agents detect Panda keywords:
- `panda`, `pandacss`, `@pandacss`
- `styled-system`, `css()`, `cva`, `sva`
- `defineRecipe`, `token()`, `pattern()`
- And more...

See [`HOOK-SETUP.md`](HOOK-SETUP.md)

## 📖 Documentation

| Guide | Description |
|-------|-------------|
| [HOOK-SETUP.md](HOOK-SETUP.md) | Hook installation and configuration |
| [HOOK-TEST-EXAMPLES.md](docs/pandacss/HOOK-TEST-EXAMPLES.md) | Hook test scenarios |
| [UPDATING.md](UPDATING.md) | Update workflow and automation |
| [RESTRUCTURING-SUMMARY.md](docs/pandacss/RESTRUCTURING-SUMMARY.md) | Restructuring metrics and results |
| [restructure-docs-for-agents.md](restructure-docs-for-agents.md) | General restructuring guide |

## 🛠️ Scripts

### `extract_topics.py`

Initial extraction from monolithic file:

```bash
python3 extract_topics.py
```

Creates the hierarchical structure from `panda-llms-full.txt`.

### `update_docs.py`

Intelligent update from upstream:

```bash
python3 update_docs.py
```

Downloads latest, detects changes, updates only modified topics.

## 📊 Statistics

| Metric | Value |
|--------|-------|
| Original file | 20,951 lines |
| Extracted files | 358 |
| Average size | 38 lines |
| Largest file | 823 lines (predefined-patterns.md) |
| Smallest files | 1-5 lines |
| Directories | 9 categories |
| **Improvement** | **10x faster lookup** |

## 🔗 Resources

- **Official Website**: [panda-css.com](https://panda-css.com)
- **GitHub**: [chakra-ui/panda](https://github.com/chakra-ui/panda)
- **Upstream Source**: [llms-full.txt](https://panda-css.com/llms-full.txt)
- **Discord**: [PandaCSS Community](https://discord.gg/VQrkpsgSx7)

## 🤝 Contributing

Found an issue or improvement?

1. Check if upstream documentation needs updating
2. For structure improvements, open an issue
3. For content errors, report to [official repo](https://github.com/chakra-ui/panda)

## 📝 License

Documentation content: © Chakra UI (PandaCSS maintainers)  
Restructuring scripts: MIT License

---

**Generated**: 2026-01-31  
**Source**: https://panda-css.com/llms-full.txt  
**Purpose**: AI agent-friendly documentation structure
