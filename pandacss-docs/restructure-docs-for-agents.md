# Documentation Restructuring for AI Agents

Guide for converting monolithic documentation into agent-friendly hierarchical markdown files.

## Problem Statement

Large monolithic documentation files (like `llms-full.txt` with 19k+ lines) are ineffective for AI agents:

- **Context overload**: Agents retrieve massive chunks of irrelevant content
- **Poor scoping**: Grep/search finds keywords but can't isolate topic context
- **Navigation failure**: No clear boundaries between topics
- **Memory waste**: Agents load thousands of lines to answer simple questions

## Solution: Hierarchical Focused Markdown

Split documentation into **topic-specific files** with shallow hierarchy and clear naming.

## Optimal File Structure

```
docs/{library-name}/
  ├── README.md                    # Quick reference + navigation
  ├── core/                        # Installation, setup, CLI
  │   ├── installation.md
  │   ├── configuration.md
  │   └── cli-reference.md
  ├── concepts/                    # Core architectural concepts
  │   ├── {concept-1}.md
  │   ├── {concept-2}.md
  │   └── {concept-n}.md
  ├── features/                    # Major features/APIs
  │   ├── {feature-1}.md
  │   ├── {feature-2}.md
  │   └── {feature-n}.md
  ├── utilities/                   # Utility functions/helpers
  │   ├── {utility-category-1}.md
  │   └── {utility-category-2}.md
  ├── guides/                      # How-to guides
  │   ├── {guide-1}.md
  │   └── {guide-2}.md
  └── migration/                   # Migration guides
      └── from-{other-library}.md
```

## File Template

Every documentation file should follow this structure:

```markdown
# {Topic Title}

> One-sentence description of what this topic covers

## Quick Example

\`\`\`typescript
// Show the MOST COMMON use case FIRST
// This is what 80% of users need
import { thing } from 'library'

const example = thing({ ... })
\`\`\`

## When to Use

[2-3 sentences about when/why to use this]

## Core Concepts

[Clear explanation of the main concept]
[Visual examples if helpful]

## API Reference

### Property/Function Name

- **Type**: `PropertyType`
- **Default**: `defaultValue`
- **Description**: What it does

[Repeat for each API surface]

## Common Patterns

### Pattern 1: {Descriptive Name}

\`\`\`typescript
// Real-world example with context
\`\`\`

### Pattern 2: {Descriptive Name}

\`\`\`typescript
// Another common use case
\`\`\`

[3-7 patterns total]

## Advanced Usage

[Optional section for complex scenarios]

## Gotchas / Common Mistakes

- ❌ **Don't**: [Anti-pattern]
- ✅ **Do**: [Correct pattern]

## Related Topics

**Core Concepts:**
- [{Related Concept}](../concepts/{file}.md) - Brief description

**Features:**
- [{Related Feature}](../features/{file}.md) - Brief description

**Guides:**
- [{Related Guide}](../guides/{file}.md) - Brief description

## Additional Resources

- [Official Docs Link](#)
- [GitHub Examples](#)
```

## File Naming Conventions

### ✅ Good Names

```
animations.md           # Clear, singular or plural noun
token-system.md         # Kebab-case for multi-word
css-function.md         # Include common abbreviations
```

### ❌ Avoid

```
AnimationDocs.md        # PascalCase inconsistent
animation_guide.md      # Snake_case harder to read  
anim.md                 # Unclear abbreviations
the-animation-system-comprehensive-guide.md  # Too verbose
```

## Optimal File Size

| Lines | Guidance |
|-------|----------|
| 100-300 | ✅ **Target range** - Complete context, easy to scan |
| 300-500 | ⚠️ **Warning** - Consider splitting if approaching 500 |
| 500+ | ❌ **Too large** - Split into subtopics |
| < 50 | ⚠️ **Too small** - Consider merging with related topic |

## Cross-Reference Pattern

Link related topics to help agents navigate:

```markdown
## Related Topics

**Prerequisites** (must understand first):
- [Topic A](../path/topic-a.md) - Why this matters

**Core Concepts** (same level):
- [Topic B](./topic-b.md) - Related functionality

**Advanced** (builds on this):
- [Topic C](../advanced/topic-c.md) - Next steps
```

## Why This Beats Alternatives

### ❌ Single Monolithic File

**Problems:**
- Agents retrieve 19k lines for simple questions
- Can't scope searches to topic
- Grep matches everywhere
- Overwhelming context

**Use when:** Never for agent consumption

### ❌ Vector Database / Embeddings

**Problems:**
- Requires infrastructure (vector DB, embedding model)
- Semantic search misses exact keywords
- Harder to maintain and update
- Overkill for structured documentation

**Use when:** Unstructured content, true semantic search needs

### ✅ Hierarchical Focused Markdown

**Benefits:**
- File name = topic → Direct targeting
- Complete context in ~200 lines
- No infrastructure needed
- Easy to maintain and version
- Works with simple grep/glob
- Fast reads, minimal irrelevant content

**Use when:** Technical documentation, API references, guides (ALWAYS)

## Agent Tool Usage

With proper structure, agents can:

```typescript
// 1. Find by file name (fastest)
glob('docs/**/animations.md')

// 2. Search within relevant scope
grep('defineKeyframes', 'docs/styling/**')

// 3. Read complete relevant context
read('docs/styling/animations.md')  // 200 lines vs 19,000
```

## Migration Process

### Step 1: Audit Existing Documentation

```bash
# Count sections in monolithic doc
grep "^#" llms-full.txt | wc -l

# Identify major topics
grep "^## " llms-full.txt | sort | uniq
```

### Step 2: Create Topic Map

List all major topics and categorize:

```
Core:
- Installation
- Configuration  
- CLI Reference

Concepts:
- Tokens
- Recipes
- Patterns
...

Features:
- CSS Function
- Recipes API
...
```

### Step 3: Create Directory Structure

```bash
mkdir -p docs/{library}/core
mkdir -p docs/{library}/concepts
mkdir -p docs/{library}/features
mkdir -p docs/{library}/guides
```

### Step 4: Extract Topics

For each topic:
1. Copy relevant sections from monolithic doc
2. Add file template structure
3. Add cross-references
4. Remove redundant explanations (DRY)

### Step 5: Create Navigation

**README.md:**
```markdown
# {Library} Documentation

## Quick Links

- [Installation](./core/installation.md)
- [Configuration](./core/configuration.md)

## Core Concepts

- [Tokens](./concepts/tokens.md) - Design token system
- [Recipes](./concepts/recipes.md) - Component variants
...

## Features

- [CSS Function](./features/css-function.md) - Style composition
...
```

### Step 6: Validate

```bash
# Check all cross-references work
find docs -name "*.md" -exec grep -l "\[.*\](.*\.md)" {} \;

# Check file sizes
find docs -name "*.md" -exec wc -l {} \; | sort -n

# Identify orphan files (no incoming links)
# (manual review recommended)
```

## Content Guidelines

### Examples First

Start every topic with a working example:

```markdown
## Quick Example

\`\`\`typescript
// Most common use case - copy-paste ready
import { css } from '../styled-system/css'

const button = css({
  bg: 'blue.500',
  color: 'white',
  padding: '2',
  borderRadius: 'md'
})
\`\`\`
```

### Progressive Disclosure

Simple → Complex:

```markdown
## Basic Usage
[Simple example]

## Common Patterns
[3-5 practical examples]

## Advanced
[Complex scenarios]
```

### Real-World Context

Include WHY, not just HOW:

```markdown
// ❌ Bad - just shows syntax
const styles = css({ display: 'flex' })

// ✅ Good - shows purpose
// Create a horizontal navigation bar
const nav = css({
  display: 'flex',
  gap: '4',
  alignItems: 'center'
})
```

### Anti-Patterns

Show what NOT to do:

```markdown
## Common Mistakes

❌ **Don't** use inline styles:
\`\`\`typescript
<div style={{ color: 'red' }}>Bad</div>
\`\`\`

✅ **Do** use css() function:
\`\`\`typescript
<div className={css({ color: 'red.500' })}>Good</div>
\`\`\`
```

## Category Organization

### Core (Installation, Setup, Tooling)

Files that users need FIRST:
- installation.md
- configuration.md
- cli-reference.md
- browser-support.md

### Concepts (Mental Models)

Core architectural ideas:
- tokens.md (design token system)
- recipes.md (variant patterns)
- patterns.md (layout primitives)
- conditions.md (responsive/pseudo)

### Features (APIs, Functions)

Specific APIs and functions:
- css-function.md
- cva-recipes.md
- slot-recipes.md
- jsx-style-props.md

### Utilities (Helpers, Tools)

Granular utility categories:
- colors.md
- spacing.md
- typography.md
- layout.md

### Guides (How-To, Tutorials)

Task-oriented documentation:
- migration-from-X.md
- dynamic-styling.md
- design-systems.md
- performance.md

## README Structure

Root README as navigation hub:

```markdown
# {Library} Documentation

> One-sentence tagline

## Getting Started

1. [Installation](./core/installation.md)
2. [Configuration](./core/configuration.md)
3. [Your First Component](./guides/first-component.md)

## Documentation Map

### 📦 Core
- [Installation](./core/installation.md) - Setup guide
- [Configuration](./core/configuration.md) - Config options
- [CLI](./core/cli-reference.md) - Command reference

### 💡 Concepts
- [Tokens](./concepts/tokens.md) - Design tokens
- [Recipes](./concepts/recipes.md) - Component variants

### ⚡ Features
- [CSS Function](./features/css-function.md) - Style composition
- [Recipes](./features/recipes.md) - Variant API

### 🎨 Utilities
- [Colors](./utilities/colors.md) - Color system
- [Typography](./utilities/typography.md) - Text styling

### 📘 Guides
- [Migration](./guides/migration.md) - Migrate from other libraries
- [Design Systems](./guides/design-systems.md) - Build design systems

## Quick Reference

[Link to cheat sheet or common patterns]

## Contributing

[Link to contribution guide]
```

## Success Metrics

After restructuring, agents should:

✅ Find relevant docs in < 2 file reads
✅ Get complete context without noise  
✅ Navigate related topics via cross-links
✅ Answer specific questions without full doc scan

## Example: PandaCSS Documentation Structure

```
docs/pandacss/
  ├── README.md
  ├── core/
  │   ├── installation.md
  │   ├── configuration.md
  │   ├── cli-reference.md
  │   └── browser-support.md
  ├── concepts/
  │   ├── tokens.md
  │   ├── recipes.md
  │   ├── patterns.md
  │   ├── conditions.md
  │   ├── utilities.md
  │   ├── cascade-layers.md
  │   ├── merging-styles.md
  │   └── writing-styles.md
  ├── features/
  │   ├── css-function.md
  │   ├── cva-recipes.md
  │   ├── config-recipes.md
  │   ├── slot-recipes.md
  │   ├── jsx-style-props.md
  │   ├── patterns-api.md
  │   └── static-css.md
  ├── styling/
  │   ├── animations.md
  │   ├── transitions.md
  │   ├── transforms.md
  │   ├── colors.md
  │   ├── gradients.md
  │   ├── typography.md
  │   ├── spacing.md
  │   ├── layout.md
  │   ├── borders.md
  │   ├── shadows.md
  │   └── effects.md
  ├── theming/
  │   ├── tokens.md
  │   ├── semantic-tokens.md
  │   ├── layer-styles.md
  │   ├── text-styles.md
  │   └── animation-styles.md
  ├── guides/
  │   ├── first-component.md
  │   ├── migration-from-styled-components.md
  │   ├── migration-from-stitches.md
  │   ├── migration-from-theme-ui.md
  │   ├── design-systems.md
  │   ├── dynamic-styling.md
  │   ├── component-library.md
  │   ├── performance.md
  │   └── debugging.md
  └── reference/
      ├── config-options.md
      ├── preset-system.md
      ├── hooks.md
      └── studio.md
```

## Anti-Patterns to Avoid

### ❌ Over-Categorization

```
docs/
  ├── core/
  │   ├── setup/
  │   │   ├── installation/
  │   │   │   ├── npm.md
  │   │   │   ├── yarn.md
  │   │   │   └── pnpm.md  # Too deep!
```

**Fix:** Keep hierarchy shallow (max 2-3 levels)

### ❌ Duplicate Content

```
concepts/tokens.md       # 500 lines about tokens
features/using-tokens.md # Same 500 lines
```

**Fix:** Single source of truth, cross-reference

### ❌ Missing Examples

```markdown
## API Reference

- `property`: Does something

[No example]  # Useless!
```

**Fix:** Every API needs working example

### ❌ Broken Cross-References

```markdown
See [Tokens](../tokens.md)  # File doesn't exist
```

**Fix:** Validate all links before publishing

## Tools for Validation

```bash
# Check for broken links
find docs -name "*.md" -exec grep -o '\[.*\](.*\.md)' {} \; | \
  sed 's/.*(\(.*\))/\1/' | while read link; do
    [ -f "$link" ] || echo "Broken: $link"
  done

# Find files > 500 lines
find docs -name "*.md" -exec wc -l {} \; | awk '$1 > 500'

# Find orphan files (no incoming references)
# (Requires custom script)

# Check for duplicate content (similar headings)
grep -rh "^## " docs | sort | uniq -c | sort -rn
```

## Maintenance

### Adding New Content

1. Identify correct category
2. Create file with template
3. Add cross-references FROM related topics
4. Add entry to README
5. Validate links

### Updating Existing Content

1. Update single source of truth
2. Update cross-references if topic changes
3. Don't duplicate - reference instead

### Deprecating Content

1. Add deprecation notice to old file
2. Link to replacement
3. Keep old file for 1-2 versions
4. Remove and redirect

## Summary

**Goal:** Enable AI agents to find complete, relevant documentation in 1-2 file reads.

**Method:** Split monolithic docs into focused markdown files with:
- Clear file names matching topics
- 100-300 lines per file
- Example-first structure
- Cross-references to related topics
- Shallow hierarchy (max 2-3 levels)

**Result:** 10x improvement in agent effectiveness, easier maintenance, better discoverability.

## Next Steps

1. Audit your monolithic documentation
2. Create topic map and directory structure
3. Extract topics using file template
4. Add cross-references
5. Create navigation README
6. Validate links and sizes
7. Test with AI agents
