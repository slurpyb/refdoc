# PandaCSS Documentation Hook

## Overview

This hook automatically reminds agents to check the local PandaCSS documentation before taking any Panda-related actions, similar to the Astro documentation hook.

## What It Does

The hook triggers on **every user prompt submission** and:

1. **Detects Panda-related keywords** in the user's message
2. **Injects mandatory context** if Panda keywords are found
3. **Forces agents** to check local documentation before responding

## Detected Keywords

The hook triggers when the user message contains any of these patterns:

- `panda` or `pandacss`
- `@pandacss` (package name)
- `styled-system` (output directory)
- `css()` (styling function)
- `cva` or `sva` (recipe functions)
- `defineRecipe`, `defineSlotRecipe`, `definePattern`
- `panda.config` (configuration file)
- `token()`, `pattern()`, `recipe()` (runtime functions)
- `layerStyle`, `textStyle`, `animationStyle` (theming)

## Installation

### 1. Script Location

```bash
~/.claude/scripts/panda-docs-reminder.py
```

### 2. Hook Configuration

Added to `~/.claude/settings.json`:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "python3 ~/.claude/scripts/panda-docs-reminder.py",
            "timeout": 5
          }
        ]
      }
    ]
  }
}
```

## How It Works

### Detection

When a user submits a message like:

```
"Help me create a button recipe with variants in Panda CSS"
```

The hook detects the keywords `panda` and `recipe` and injects this context:

```
MANDATORY PANDA CSS DOCUMENTATION CHECK:

Before answering or taking ANY action on Panda CSS related work, you MUST:

1. Check local documentation first: Use Read/Glob/Grep tools to search:
   - Start: docs/pandacss/README.md (navigation hub)
   - Concepts: docs/pandacss/concepts/
   - Styling: docs/pandacss/styling/
   - Theming: docs/pandacss/theming/
   - Customization: docs/pandacss/customization/
   ...

2. Search strategy:
   - Use: glob('docs/pandacss/**/*{topic}*.md')
   - Use: grep('{keyword}', 'docs/pandacss/{category}/**')
   - Read: Specific topic files (100-500 lines each)

3. Never rely on memory alone for:
   - Panda CSS APIs
   - Configuration options
   - Token system
   - Recipe patterns
   ...
```

### No Detection

When a user submits a non-Panda message like:

```
"Help me write a React component"
```

The hook returns empty output and doesn't inject any context.

## Agent Workflow

When the hook triggers, agents are forced to:

1. **Start with README**: Read `docs/pandacss/README.md` for navigation
2. **Find relevant topic**: Use `glob()` to find specific topic files
3. **Search within category**: Use `grep()` to search within relevant directories
4. **Read focused content**: Read the specific topic file (100-500 lines)
5. **Apply knowledge**: Use the up-to-date documentation instead of memory

## Testing

Test the hook manually:

```bash
# Should trigger
echo "I need help with panda css recipes" | python3 ~/.claude/scripts/panda-docs-reminder.py | jq .

# Should NOT trigger
echo "how do i use react hooks" | python3 ~/.claude/scripts/panda-docs-reminder.py | jq .
```

## Benefits

### Before Hook
- ❌ Agents rely on outdated training data
- ❌ Miss new features and APIs
- ❌ Provide incorrect configuration examples
- ❌ Slow to find documentation

### After Hook
- ✅ Always check current documentation first
- ✅ Access 358 focused topic files
- ✅ Find answers in 1-2 file reads
- ✅ Use correct, up-to-date APIs
- ✅ Navigate via hierarchical structure

## Documentation Structure

The hook directs agents to this structure:

```
docs/pandacss/
├── README.md                   # Start here
├── overview/                   # Getting started (40 files)
├── installation/               # Framework guides (61 files)
├── concepts/                   # Core concepts (100 files)
├── theming/                    # Tokens, styles (34 files)
├── styling/                    # CSS utilities (80 files)
├── customization/              # Custom patterns (32 files)
├── guides/                     # How-to guides (38 files)
├── migration/                  # Migration guides (31 files)
└── reference/                  # CLI, config (2 files)
```

## Customization

### Add More Keywords

Edit `~/.claude/scripts/panda-docs-reminder.py`:

```python
PANDA_KEYWORDS = [
    r'\bpanda\b',
    r'\byour-keyword\b',  # Add here
    # ...
]
```

### Change Message

Edit the `MANDATORY_MESSAGE` variable in the script.

### Adjust Timeout

Edit `~/.claude/settings.json`:

```json
{
  "type": "command",
  "command": "python3 ~/.claude/scripts/panda-docs-reminder.py",
  "timeout": 10  // Increase if needed
}
```

## Troubleshooting

### Hook Not Triggering

1. Check script exists:
   ```bash
   ls -la ~/.claude/scripts/panda-docs-reminder.py
   ```

2. Check script is executable:
   ```bash
   chmod +x ~/.claude/scripts/panda-docs-reminder.py
   ```

3. Test manually:
   ```bash
   echo "panda css" | python3 ~/.claude/scripts/panda-docs-reminder.py
   ```

### Hook Errors

Check Claude Code logs for hook execution errors. Common issues:

- Python not in PATH
- Script syntax errors
- JSON formatting issues

## Maintenance

When PandaCSS documentation is updated:

1. **Re-run extraction**: `python3 extract_topics.py`
2. **Hook automatically works**: No changes needed - it points to directory structure
3. **Update keywords**: Add new API names to `PANDA_KEYWORDS` if needed

## Related Files

- **Hook script**: `~/.claude/scripts/panda-docs-reminder.py`
- **Settings**: `~/.claude/settings.json`
- **Documentation**: `docs/pandacss/`
- **Extraction script**: `extract_topics.py`
- **Restructuring guide**: `restructure-docs-for-agents.md`

---

**Created**: 2026-01-31  
**Purpose**: Force agents to check local PandaCSS documentation before responding  
**Trigger**: User mentions Panda-related keywords
