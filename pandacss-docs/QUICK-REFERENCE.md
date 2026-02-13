# Quick Reference

## For Users: Finding Documentation

**Start here**: [`docs/pandacss/README.md`](docs/pandacss/README.md)

### By Category

| What you need | Where to look |
|---------------|---------------|
| Getting started | `docs/pandacss/overview/` |
| Framework setup | `docs/pandacss/installation/` |
| Core concepts | `docs/pandacss/concepts/` |
| Theming/tokens | `docs/pandacss/theming/` |
| CSS utilities | `docs/pandacss/styling/` |
| Custom config | `docs/pandacss/customization/` |
| How-to guides | `docs/pandacss/guides/` |
| Migration | `docs/pandacss/migration/` |
| CLI/config | `docs/pandacss/reference/` |

### Common Topics

```bash
# Recipes
docs/pandacss/concepts/recipes.md

# Tokens
docs/pandacss/theming/tokens.md

# Patterns
docs/pandacss/concepts/patterns.md

# Configuration
docs/pandacss/reference/configuring-panda.md

# Installation
docs/pandacss/installation/using-{framework}.md
```

## For Maintainers: Updating Docs

### Check for Updates

```bash
python3 update_docs.py
```

### Full Re-extraction

```bash
python3 extract_topics.py
```

### GitHub Action

- **Auto-runs**: Daily at midnight UTC
- **Manual trigger**: Actions → Update PandaCSS Documentation → Run workflow
- **Output**: Creates PR with update summary

## For Developers: Hook System

### Test Hook Detection

```bash
# Should trigger ✅
echo "How do I use panda css recipes?" | python3 ~/.claude/scripts/panda-docs-reminder.py

# Should NOT trigger ❌
echo "How do I use React hooks?" | python3 ~/.claude/scripts/panda-docs-reminder.py
```

### Keyword Triggers

Hook activates on: `panda`, `pandacss`, `@pandacss`, `styled-system`, `css()`, `cva`, `sva`, `defineRecipe`, `token()`, `pattern()`, etc.

## File Structure

```
.
├── docs/pandacss/              # 358 topic files
│   ├── README.md               # Navigation hub
│   ├── overview/               # 40 files
│   ├── installation/           # 61 files
│   ├── concepts/               # 100 files
│   ├── theming/                # 34 files
│   ├── styling/                # 80 files
│   ├── customization/          # 32 files
│   ├── guides/                 # 38 files
│   ├── migration/              # 31 files
│   └── reference/              # 2 files
│
├── extract_topics.py           # Initial extraction
├── update_docs.py              # Smart updates
├── .docs-version.json          # Version tracking (gitignored)
├── panda-llms-full.txt         # Cached source (gitignored)
│
├── HOOK-SETUP.md               # Hook guide
├── UPDATING.md                 # Update guide
└── README.md                   # This overview
```

## Common Commands

```bash
# Update from upstream
python3 update_docs.py

# Check git status
git status

# View changes
git diff docs/pandacss/

# Commit updates
git add docs/pandacss/ .docs-version.json
git commit -m "docs: update from upstream"
git push

# View update summary
cat UPDATE-*.md

# Check version
cat .docs-version.json | jq .
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Hook not triggering | Check `~/.claude/settings.json` |
| Update fails | Ensure `extract_topics.py` exists |
| Hash mismatch | Run `rm .docs-version.json && python3 extract_topics.py` |
| GitHub Action not working | Check repo permissions for PRs |

## Links

- [Complete Update Guide](UPDATING.md)
- [Hook Setup](HOOK-SETUP.md)
- [Restructuring Summary](docs/pandacss/RESTRUCTURING-SUMMARY.md)
- [Upstream Source](https://panda-css.com/llms-full.txt)
