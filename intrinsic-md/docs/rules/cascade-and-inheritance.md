# Cascade and Inheritance

Work with the cascade, not against it. Style at the highest level possible; use blocks only for minimal context-specific overrides.

## DON'T

```css
/* Styling every element individually */
.card h2 { font-family: 'Inter', sans-serif; color: #333; }
.card p { font-family: 'Inter', sans-serif; color: #333; line-height: 1.5; }
.sidebar h3 { font-family: 'Inter', sans-serif; color: #333; }
.footer p { font-family: 'Inter', sans-serif; color: #333; line-height: 1.5; }

/* Hardcoded spacing in every block */
.card { margin-bottom: 1.5rem; }
.section { margin-bottom: 2rem; }
.aside { margin-bottom: 1.5rem; }
```

## DO

### Global styles on high-level selectors

```css
:root {
  --color-text: #333;
  --font-base: 'Inter', sans-serif;
}

body {
  font-family: var(--font-base);
  color: var(--color-text);
  line-height: 1.5;
}
```

### Exception-based approach

```css
/* Apply to everything, override where needed */
* {
  max-inline-size: 60ch;
}

html,
body,
div,
header,
nav,
main,
footer,
section {
  max-inline-size: none;
}
```

### Flow utility for rhythm

```css
.flow > * + * {
  margin-block-start: var(--flow-space, var(--s1));
}

/* Contextual override via custom property */
.card {
  --flow-space: var(--s0);
}
```

### Design tokens via utilities, not hardcoded in blocks

```css
/* Utility classes apply tokens */
.text-1 { font-size: var(--s1); }
.text-2 { font-size: var(--s2); }
.gap-0 { --flow-space: var(--s0); }
.gap-1 { --flow-space: var(--s1); }

/* Block CSS stays minimal */
.card {
  background: var(--color-surface);
  border-radius: var(--radius);
}
```

## Rules

1. Set typography, color, and line-height on `body` -- let inheritance do the work
2. Blocks contain only context-specific overrides, not restatements of global styles
3. Use the flow utility (`.flow > * + *`) for vertical rhythm instead of per-element margins
4. Override flow spacing via `--flow-space` custom property, not new margin declarations
5. Apply design tokens through utility classes in HTML, not hardcoded values in block CSS
6. Use the exception pattern: apply broadly to `*`, then remove from containers
7. Never repeat a property value that would be inherited from an ancestor
