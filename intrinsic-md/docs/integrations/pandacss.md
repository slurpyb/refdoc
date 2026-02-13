# Panda CSS

Panda CSS implements the CUBE CSS methodology through tokens, recipes, patterns, and atomic classes.

## CUBE CSS Layer Mapping

```
CUBE Layer     → Panda CSS Equivalent
───────────────────────────────────────────────────────────────
CSS (global)   → globalCss in panda.config.ts, preflight/reset
Composition    → Patterns (stack, flex, grid, wrap, center, container, cq)
Utility        → Token-generated atomic classes, css() with tokens
Block          → Config recipes (defineRecipe, defineSlotRecipe)
Exception      → data-state attributes (NOT recipe variants)
```

## Principle Mapping

| Principle | Panda CSS Implementation |
|-----------|--------------------------|
| Cascade is a feature | `@layer` system: recipes layer > utilities layer |
| Hint, don't prescribe | Token values and patterns, not pixel-perfect declarations |
| Relative units only | Token scale maps to rem/em, never px |
| Composition over components | Patterns (stack, flex, grid) handle layout |
| Data attributes for state | `data-state` selectors in recipes, not variant props |

## Layer by Layer

### Global CSS (CUBE: CSS Layer)

The reset, custom properties, and base typography:

```typescript
// panda.config.ts
export default defineConfig({
  globalCss: {
    html: {
      lineHeight: '1.5',
      fontFamily: 'body',
      color: 'text.primary',
    },
    '*, *::before, *::after': {
      boxSizing: 'border-box',
      margin: '0',
    },
    'h1, h2, h3': {
      lineHeight: '1.1',
      textWrap: 'balance',
    },
  },
})
```

### Composition (CUBE: Composition Layer)

Panda patterns handle layout. These map directly to Every Layout primitives:

```typescript
// In .astro or React components
import { stack, grid, flex, center, wrap } from 'styled-system/patterns'

// Stack: vertical flow with consistent spacing
<div class={stack({ gap: 'm', direction: 'column' })}>

// Grid: intrinsic grid (NO media queries)
<div class={grid({ minChildWidth: '20rem', gap: 'l' })}>

// Cluster: horizontal wrapping layout
<div class={wrap({ gap: 's' })}>

// Center: constrained content width
<div class={center({ maxW: '65ch' })}>
```

### Utility (CUBE: Utility Layer)

Token-based atomic classes for one-off adjustments:

```typescript
import { css } from 'styled-system/css'

// Token references, never raw values
<p class={css({ color: 'text.secondary', fontSize: 'step.0', paddingBlockStart: 's' })}>
```

### Block (CUBE: Block Layer)

Config recipes define skeletal component styles. Keep them lean (80-100 lines max):

```typescript
// panda.config.ts
import { defineRecipe } from '@pandacss/dev'

export const cardRecipe = defineRecipe({
  className: 'card',
  base: {
    display: 'grid',
    gap: 's',
    padding: 'm',
    borderRadius: 'sm',
    backgroundColor: 'surface.primary',
    // Logical properties only
    borderInlineStart: '3px solid',
    borderColor: 'border.default',
  },
  variants: {
    prominence: {
      default: {},
      featured: {
        borderColor: 'border.accent',
        backgroundColor: 'surface.accent',
      },
    },
  },
  defaultVariants: {
    prominence: 'default',
  },
})
```

### Exception (CUBE: Exception Layer)

Use `data-state` attributes, not recipe variants, for runtime state:

```typescript
// In the recipe, target data attributes
export const buttonRecipe = defineRecipe({
  className: 'button',
  base: {
    // Default state
    cursor: 'pointer',
    // Exception: disabled state via data attribute
    '&[data-state="disabled"]': {
      opacity: '0.5',
      cursor: 'not-allowed',
    },
    '&[data-state="loading"]': {
      cursor: 'wait',
    },
  },
})
```

```html
<!-- In the template -->
<button class={button()} data-state={isLoading ? 'loading' : isDisabled ? 'disabled' : undefined}>
  Submit
</button>
```

### Slot Recipes for Multi-Part Components

```typescript
import { defineSlotRecipe } from '@pandacss/dev'

export const dialogRecipe = defineSlotRecipe({
  className: 'dialog',
  slots: ['root', 'backdrop', 'content', 'header', 'body', 'footer'],
  base: {
    root: { position: 'fixed', inset: '0' },
    backdrop: { backgroundColor: 'overlay', inset: '0', position: 'fixed' },
    content: {
      maxInlineSize: '40rem',
      padding: 'l',
      backgroundColor: 'surface.primary',
      borderRadius: 'md',
    },
    header: { marginBlockEnd: 'm' },
    body: { marginBlockEnd: 'l' },
    footer: { display: 'flex', justifyContent: 'flex-end', gap: 's' },
  },
})
```

## DO

- Define recipes in `panda.config.ts` for all reusable components
- Use Panda patterns (`stack`, `flex`, `grid`, `wrap`, `center`) for composition
- Use token values exclusively -- never raw values
- Use `data-state` attributes for component states, not recipe variants for state management
- Keep `css()` for truly one-off situations
- Use logical properties (`paddingInlineStart`, `marginBlockEnd`) in all recipes
- Keep recipes skeletal: 80-100 lines max, like CUBE blocks
- Use the `@layer` system -- recipes are lower specificity than utilities by design

## DON'T

- Use `css()` with arbitrary px values -- use token references (`bg: 'red.400'`, `padding: '4'`)
- Use responsive conditions for layout switching (`{base: '1fr', md: '1fr 1fr'}`) -- use intrinsic patterns instead
- Create massive recipes with 200+ lines -- recipes should be skeletal
- Use `css()` inline everywhere like Tailwind -- prefer config recipes for reusable components
- Use Panda's responsive breakpoints (`{sm: ..., md: ..., lg: ...}`) for layout -- they are media queries underneath
- Put colors, font sizes, or spacing as raw values -- always use tokens
- Use recipe variants for interactive state -- use `data-state` attributes

## Responsive Layout: Intrinsic, Not Extrinsic

```typescript
// WRONG: Media query layout (extrinsic)
<div class={css({
  display: 'grid',
  gridTemplateColumns: { base: '1fr', md: '1fr 1fr', lg: '1fr 1fr 1fr' },
})}>

// RIGHT: Intrinsic layout (browser decides)
<div class={grid({ minChildWidth: '18rem', gap: 'l' })}>
```

The intrinsic version creates as many columns as fit, with no breakpoints.
