# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Purpose

This is a documentation and knowledge base for Shopify Liquid theme development, providing AI assistants with context-aware rules and standards. It wraps Shopify's official `theme-liquid-docs` repository with living standards, examples, and AI context files for Claude, Cursor, and GitHub Copilot.

## Repository Structure

```
liquid-llms/
├── cursor-rules/          # Cursor IDE .mdc rules for Shopify Liquid
├── examples/              # Working Liquid examples (snippets, sections, blocks)
├── standards/             # Living documentation standards (17 markdown files)
└── theme-liquid-docs/     # Shopify's official theme-liquid-docs package
    ├── ai/                # AI context files (claude/, cursor/rules/, github/)
    ├── data/              # Authoritative JSON: filters.json, tags.json, objects.json
    ├── schemas/           # JSON Schemas for section, block, settings, translations
    └── tests/             # Vitest tests for schema validation
```

## Commands

All commands run from `theme-liquid-docs/`:

```bash
yarn test          # Run Vitest schema validation tests
yarn format        # Prettier write for schemas/theme/*.json
yarn format:check  # Prettier check for schemas/theme/*.json
```

CI runs on Node 18.x/20.x across Windows and Ubuntu.

## Key Files

- **`theme-liquid-docs/ai/claude/CLAUDE.md`** -- The comprehensive Shopify Liquid instruction set (1,485 lines). This is the primary AI context document covering theme architecture, Liquid syntax, schema best practices, LiquidDoc format, and localization.
- **`theme-liquid-docs/data/`** -- Authoritative JSON data for all Liquid filters, tags, and objects (30k+ lines total). This is the source of truth for Shopify's Liquid API.
- **`theme-liquid-docs/schemas/`** -- JSON Schemas used to validate section schemas (`section.json`), block schemas (`theme_block.json`), settings (`settings.json`), and translations (`translations.json`).
- **`standards/META.md`** -- Defines the living documentation philosophy: all standards evolve continuously, are updated during development (not as a separate task), and reflect actual practices.

## Architecture Concepts

### Multi-AI Context System

The same Shopify Liquid knowledge is packaged in three formats:
- **Claude**: Single comprehensive CLAUDE.md in `ai/claude/`
- **Cursor**: Modular `.mdc` rule files in `ai/cursor/rules/` (12 files by concern)
- **GitHub Copilot**: `copilot-instructions.md` in `ai/github/`

The root `cursor-rules/` directory contains a separate set of 6 `.mdc` files prefixed `shopify-*` for use outside the theme-liquid-docs subtree.

### Living Documentation

Standards in `standards/` follow the META.md philosophy -- they are updated immediately when patterns are discovered, edge cases encountered, or errors found. They cover: Liquid syntax, blocks, sections, snippets, CSS, JavaScript, HTML, schemas, assets, locales, localization, templates, theme settings, color systems, and accessibility patterns.

### Schema Validation Pipeline

The test suite validates JSON Schemas against fixtures in `tests/fixtures/`. Tests cover section schemas, block schemas, translation schemas, theme settings, conditional settings (`visible_if`), and IDE integration (hover, completion). Schemas are the authoritative validation source for `{% schema %}` tags in Liquid files.

### Shopify Theme Architecture (Quick Reference)

- **sections/** -- Full-width customizable modules with `{% schema %}` tags
- **blocks/** -- Nestable customizable components with `{% schema %}` tags; require `{% doc %}` when statically rendered
- **snippets/** -- Reusable fragments rendered via `{% render %}`; require `{% doc %}` header
- **layout/** -- HTML wrappers; must include `{{ content_for_header }}` and `{{ content_for_layout }}`
- **CSS/JS** -- Use `{% stylesheet %}` and `{% javascript %}` tags (supported in snippets, blocks, sections only)
- **Locales** -- All user-facing text uses `{{ 'key' | t }}`; validate with `schemas/translations.json`

## Skills (Slash Commands)

Available via `/command-name` when working in this repo:

| Command | Purpose |
|---------|---------|
| `/liquid-review` | Review `.liquid` files against all project standards (structure, syntax, localization, CSS, JS) |
| `/liquid-section` | Generate a new section with proper schema, translations, BEM CSS, and `{% content_for 'blocks' %}` |
| `/liquid-block` | Generate a new block with `{% doc %}`, `{{ block.shopify_attributes }}`, schema, and scoped CSS |
| `/liquid-snippet` | Generate a new snippet with `{% doc %}`, parameter defaults, and scoped CSS |
| `/liquid-schema` | Validate or generate `{% schema %}` JSON against `./theme-liquid-docs/schemas/` |

## Hooks (Automatic Checks)

These hooks run automatically when editing files in this repo:

**PostToolUse on `.liquid` files:**
- Snippets missing `{% doc %}` tag
- Sections/blocks missing `{% schema %}` tag
- Blocks missing `{{ block.shopify_attributes }}`
- Hardcoded English text (should use `{{ 'key' | t }}`)
- Liquid output tags inside `{% stylesheet %}` or `{% javascript %}` (not rendered there)
- `{% include %}` usage (deprecated; use `{% render %}`)
- ID selectors in `{% stylesheet %}` blocks
- `!important` in `{% stylesheet %}` blocks

**PostToolUse on `locales/*.json`:**
- Invalid JSON syntax
- Translation keys nested deeper than 3 levels

**PreToolUse on `sections/` and `blocks/` writes:**
- Parentheses in Liquid conditions (not supported)
- Ternary operators (not supported in Liquid)

## When Editing This Repository

- Follow the living documentation philosophy: update standards when you discover patterns or edge cases
- The `theme-liquid-docs/` subtree is Shopify's official package -- treat its `data/` and `schemas/` as authoritative
- Validate schema changes by running `yarn test` from `theme-liquid-docs/`
- Prettier config: LF line endings, trailing commas, 2-space indent, semicolons, single quotes, 100 char width
