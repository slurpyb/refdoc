# No Pixel Units

Never use px for font-size, spacing, or layout dimensions. Use relative units that respect user preferences and scale proportionally.

## DON'T

```css
h1 { font-size: 32px; }
.card { padding: 16px; margin-bottom: 24px; }
.container { max-width: 1200px; }
.icon { width: 18px; height: 18px; }
```

## DO

```css
h1 { font-size: var(--s3); }
.card { padding: var(--s0); margin-block-end: var(--s1); }
.container { max-inline-size: 80rem; }
.icon { inline-size: 0.75em; block-size: 0.75em; } /* or 1cap */
```

### Unit Guide

| Unit | Use for |
|------|---------|
| `rem` | Font size, block-level spacing, layout dimensions |
| `em` | Inline elements, icon sizing relative to text, component-internal spacing |
| `ch` | Measure / line-length constraints |
| `cap` | Icon sizing aligned to capital letter height |
| `%` | Fluid widths within containers |
| `fr` | Grid track sizing |
| `vi` / `vb` | Viewport-relative logical units |

### Modular Scale Custom Properties

```css
:root {
  --ratio: 1.5;
  --s-2: calc(var(--s0) / var(--ratio) / var(--ratio));
  --s-1: calc(var(--s0) / var(--ratio));
  --s0: 1rem;
  --s1: calc(var(--s0) * var(--ratio));
  --s2: calc(var(--s0) * var(--ratio) * var(--ratio));
  --s3: calc(var(--s0) * var(--ratio) * var(--ratio) * var(--ratio));
}
```

### Measure Constraint

```css
.prose {
  max-inline-size: 60ch;
}
```

## Exception

```css
/* 1px borders are acceptable */
.divider { border-block-end: 1px solid var(--color-border); }
```

## Rules

1. Never use `px` for `font-size` -- use `rem` or modular scale tokens
2. Never use `px` for `margin`, `padding`, `gap` -- use modular scale tokens
3. Never use `px` for `width`, `max-width`, layout dimensions -- use `rem`, `ch`, or `%`
4. Use `em` for icon sizing so icons scale with their text context
5. Use `ch` for line-length / measure constraints
6. Define spacing as modular scale custom properties (`--s0`, `--s1`, etc.)
7. Only acceptable `px` use: thin borders (`1px`)
