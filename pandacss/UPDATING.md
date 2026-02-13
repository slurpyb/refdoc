# Updating Documentation from Upstream

This guide explains how to track and update the restructured PandaCSS documentation when the upstream source changes.

## Overview

**Problem**: The upstream documentation at `https://panda-css.com/llms-full.txt` may be updated with new topics, modified content, or removed sections.

**Solution**: Intelligent update system that:
- Tracks upstream changes via SHA256 hashing
- Detects added, modified, and removed topics
- Updates only changed files (not full re-extraction)
- Maintains version history
- Creates detailed update summaries

## Quick Start

### Manual Update

```bash
# Check for and apply updates
python3 update_docs.py
```

This will:
1. Download the latest `llms-full.txt` from upstream
2. Compare with cached version using hashes
3. Detect which topics changed
4. Update only the modified files
5. Generate an update summary (`UPDATE-YYYYMMDD-HHMMSS.md`)
6. Save version tracking info (`.docs-version.json`)

### Automated Updates (GitHub Actions)

The repository includes a GitHub Action (`.github/workflows/update-docs.yml`) that:
- Runs daily at midnight UTC
- Checks for upstream changes
- Creates a Pull Request if updates found
- Includes detailed summary of changes

**Manual trigger:**
```bash
# Via GitHub UI: Actions → Update PandaCSS Documentation → Run workflow
# Or via GitHub CLI:
gh workflow run update-docs.yml
```

## How It Works

### 1. Version Tracking

The system maintains `.docs-version.json` with:

```json
{
  "last_updated": "2026-01-31T23:30:00.000000",
  "upstream_hash": "abc123...",
  "topic_hashes": {
    "Overview::Browser Support": "def456...",
    "Concepts::Recipes": "ghi789...",
    ...
  }
}
```

Each topic has:
- **Section** (e.g., "Concepts")
- **Topic name** (e.g., "Recipes")
- **Content hash** (SHA256 of the topic markdown)

### 2. Change Detection

On each run, the script:

1. **Downloads** latest `llms-full.txt`
2. **Computes** overall hash
3. **Compares** with cached version
4. **If unchanged**: Exit early (nothing to do)
5. **If changed**: Parse and compare individual topics

**Per-topic comparison:**
```python
Section::Topic → Hash

# Added topics: Present in new, absent in old
# Modified topics: Present in both, different hashes
# Removed topics: Present in old, absent in new
```

### 3. Selective Updates

Only updates files for changed topics:

| Change Type | Action |
|-------------|--------|
| **Added** | Create new `.md` file in appropriate directory |
| **Modified** | Overwrite existing `.md` file with new content |
| **Removed** | Delete corresponding `.md` file |

**Unchanged topics** are left untouched, preserving:
- File timestamps
- Git history
- Any manual enhancements (if made)

### 4. Update Summary

Generates `UPDATE-YYYYMMDD-HHMMSS.md`:

```markdown
# Documentation Update Summary

**Date**: 2026-02-01 00:05:30
**Upstream**: https://panda-css.com/llms-full.txt
**New Hash**: a1b2c3d4e5f6

## Changes

- **Added**: 3 topics
- **Modified**: 12 topics
- **Removed**: 1 topic

## Updated Files (16)

- `docs/pandacss/concepts/new-feature.md`
- `docs/pandacss/theming/tokens.md`
...

### Added Topics

- **Concepts**: New Pattern API
- **Features**: Server Actions Support
...

### Modified Topics

- **Theming**: Tokens
- **Concepts**: Recipes
...

### Removed Topics

- **Migration**: Legacy API
```

## Directory Structure

```
.
├── update_docs.py              # Intelligent update script
├── .docs-version.json          # Version tracking (gitignored)
├── panda-llms-full.txt         # Cached upstream (gitignored)
├── UPDATE-*.md                 # Update summaries (gitignored)
├── .github/
│   └── workflows/
│       └── update-docs.yml     # Automated update workflow
└── docs/pandacss/              # Restructured documentation
    ├── README.md
    ├── concepts/
    ├── theming/
    └── ...
```

## Workflow Examples

### Example 1: Daily Automated Check

**Scenario**: GitHub Action runs at midnight

```bash
# 1. Action triggers
# 2. Downloads upstream
# 3. Compares hashes
# 4. Detects: 2 modified, 1 added topic
# 5. Updates 3 files
# 6. Creates PR: "📚 Update PandaCSS Documentation"
# 7. PR includes summary of changes
```

**Developer action**: Review and merge PR

### Example 2: Manual Update After Release

**Scenario**: PandaCSS v0.50.0 released with new features

```bash
# Run update script
python3 update_docs.py

# Output:
# PandaCSS Documentation Updater
# ==================================================
# Downloading from https://panda-css.com/llms-full.txt...
# ✅ Cached to panda-llms-full.txt
# 
# 📊 Changes detected: 5 added, 8 modified, 0 removed
# 
# Updating documentation...
# ✅ Added: docs/pandacss/features/container-queries-v2.md
# ✅ Added: docs/pandacss/concepts/virtual-layers.md
# 🔄 Updated: docs/pandacss/theming/tokens.md
# 🔄 Updated: docs/pandacss/concepts/recipes.md
# ...
# 
# ✅ Update complete!
# 📄 Summary: UPDATE-20260201-010530.md
# 
# Updated 13 files

# Review changes
git status
git diff

# Commit
git add docs/pandacss/ .docs-version.json
git commit -m "docs: update from PandaCSS v0.50.0"
git push
```

### Example 3: No Changes

**Scenario**: Running update when upstream hasn't changed

```bash
python3 update_docs.py

# Output:
# PandaCSS Documentation Updater
# ==================================================
# Downloading from https://panda-css.com/llms-full.txt...
# ✅ Cached to panda-llms-full.txt
# 
# ✨ Documentation is up to date!
# Last updated: 2026-01-31T23:30:00.000000
```

## .gitignore Recommendations

Add to `.gitignore`:

```gitignore
# Version tracking (local state)
.docs-version.json

# Cached upstream source
panda-llms-full.txt

# Update summaries (transient)
UPDATE-*.md
```

**Why gitignore these files?**
- `.docs-version.json`: Local state, regenerated on each machine
- `panda-llms-full.txt`: Cached download, always fetchable
- `UPDATE-*.md`: Transient summaries, included in PR descriptions

## Customization

### Change Update Schedule

Edit `.github/workflows/update-docs.yml`:

```yaml
on:
  schedule:
    - cron: '0 12 * * 1'  # Weekly on Monday at noon
```

[Cron syntax reference](https://crontab.guru/)

### Modify Section Mapping

If upstream adds new sections, update `extract_topics.py`:

```python
SECTION_TO_DIR = {
    "Overview": "overview",
    "NewSection": "new-section",  # Add here
    ...
}
```

Then run:
```bash
python3 update_docs.py
```

### Add Post-Update Hooks

Edit `update_docs.py`:

```python
def main():
    # ... existing update logic ...
    
    # Custom post-update actions
    subprocess.run(["git", "add", "-A"])
    subprocess.run(["npm", "run", "build"])  # If you have a docs site
```

## Troubleshooting

### Update Script Fails

**Error**: `ImportError: No module named 'extract_topics'`

**Fix**: Ensure `extract_topics.py` is in the same directory:
```bash
ls extract_topics.py update_docs.py
```

### Hash Mismatch After Manual Edits

**Problem**: You manually edited a topic file, now updates fail

**Solution**: Either:
1. **Revert manual changes** before updating
2. **Re-run full extraction** after manual edits to update hashes:
   ```bash
   rm .docs-version.json
   python3 extract_topics.py
   ```

### GitHub Action Not Creating PR

**Check**:
1. Action has `write` permissions for PRs
2. Repository settings allow GitHub Actions to create PRs
3. Check Action logs for errors

## Best Practices

1. **Review before merge**: Always review auto-generated PRs
2. **Test locally first**: Run `python3 update_docs.py` locally before relying on automation
3. **Track major updates**: Tag releases when significant upstream changes occur
4. **Monitor frequency**: Adjust cron schedule based on PandaCSS release cadence
5. **Preserve enhancements**: If you add custom content, keep it in separate files

## Version History

Track major documentation updates:

```bash
# Tag documentation versions
git tag -a docs-v1.0 -m "Initial restructured docs"
git tag -a docs-v1.1 -m "Updated for PandaCSS v0.50.0"
git push --tags
```

## Related Files

- **Update script**: `update_docs.py`
- **Extraction script**: `extract_topics.py`
- **GitHub workflow**: `.github/workflows/update-docs.yml`
- **Hook setup**: `HOOK-SETUP.md`
- **Restructuring guide**: `restructure-docs-for-agents.md`

---

**Last Updated**: 2026-01-31  
**Upstream Source**: https://panda-css.com/llms-full.txt  
**Upstream Check**: `curl -I https://panda-css.com/llms-full.txt` (check Last-Modified header)
