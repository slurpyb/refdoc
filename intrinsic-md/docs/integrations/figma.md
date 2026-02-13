# Figma

Figma communicates design intent. Code determines implementation. Translate intent to intrinsic patterns, not pixels to properties.

## Principle Mapping

| Principle | Figma Translation |
|-----------|-------------------|
| Content out, not canvas in | Figma frame widths are suggestions, not constraints |
| Hint, don't prescribe | Figma shows ONE possible rendering, code handles ALL renderings |
| Intrinsic over extrinsic | Multiple Figma frames at different sizes = one intrinsic layout in code |
| Relative units only | Map Figma px values to nearest Utopia token, never use raw px |

## The Translation Mental Model

Figma shows a specific rendering at a specific size. Code describes the rules that produce that rendering AND every other valid rendering:

```
Figma shows:          Code describes:
─────────────         ──────────────────────────
320px frame           "These items wrap when
  [A]                  there isn't enough space
  [B]                  for them to sit side by side,
  [C]                  with a minimum item width
                       of 18rem."
1024px frame
  [A] [B] [C]        = grid-l min="18rem"
```

One custom element. Zero breakpoints. Both Figma frames are satisfied.

## Auto-Layout to Layout Primitive

Figma's auto-layout maps directly to Every Layout primitives:

| Figma Auto-Layout | Layout Primitive | Code |
|-------------------|-----------------|------|
| Vertical, fixed spacing | Stack | `<stack-l space="var(--space-m)">` |
| Horizontal, fixed spacing | Cluster | `<cluster-l space="var(--space-s)">` |
| Horizontal, space-between | Cluster | `<cluster-l justify="space-between">` |
| Wrap enabled | Cluster or Grid | `<grid-l min="18rem">` |
| Fill container (horizontal) | Sidebar or Grid | Depends on content relationship |
| Two columns, one fixed width | Sidebar | `<sidebar-l sideWidth="15rem">` |
| Centered content, max width | Center | `<center-l max="65ch">` |
| Vertical fill, centered item | Cover | `<cover-l centered="h1">` |

## Spacing Translation

Map Figma spacing values to the nearest Utopia space token:

```
Figma value    → Utopia token
───────────────────────────────
4px            → --space-3xs
8px            → --space-2xs
12px           → --space-xs
16px           → --space-s
24px           → --space-m
32px           → --space-l
48px           → --space-xl
64px           → --space-2xl
96px           → --space-3xl
```

If a Figma value falls between tokens, use the nearest token. The design system has intentional steps -- honor them:

```
Figma says 20px → Don't use 20px. Use --space-s (16px) or --space-m (24px).
                  Ask the designer which step they intended.
```

## Typography Translation

Map Figma text styles to Utopia type steps:

```
Figma text style     → Utopia step
──────────────────────────────────
Body / 16px          → --step-0
Body Small / 14px    → --step--1
Caption / 12px       → --step--2
H4 / 20px            → --step-1
H3 / 24px            → --step-2
H2 / 30px            → --step-3
H1 / 36px            → --step-4
Display / 48px       → --step-5
```

These are approximations. The actual rendered sizes will be fluid ranges, not fixed values. A `--step-3` heading will be ~24px at 320px viewport and ~30px at 1440px viewport.

## Component Variants Translation

Figma component variants map to different layers in CUBE CSS:

| Figma Concept | CUBE Layer | Code Implementation |
|---------------|-----------|---------------------|
| Component base | Block | Panda `defineRecipe` base styles |
| Visual variants (size, prominence) | Block variant | Recipe `variants` |
| State variants (hover, disabled, loading) | Exception | `data-state` attributes |
| Responsive variants (mobile, tablet, desktop) | Composition | Intrinsic layout (no code variants needed) |

```typescript
// Figma shows: Button / Primary / Large / Disabled
// Translation:
//   "Button" = recipe name
//   "Primary" = variant: prominence
//   "Large" = variant: size
//   "Disabled" = data-state attribute (exception, not variant)

const button = defineRecipe({
  className: 'button',
  base: { /* ... */ },
  variants: {
    prominence: {
      primary: { /* ... */ },
      secondary: { /* ... */ },
    },
    size: {
      default: { /* ... */ },
      large: { /* ... */ },
    },
  },
})
```

```html
<!-- Disabled is a state, not a visual variant -->
<button class="button button--prominence_primary button--size_large" data-state="disabled">
  Submit
</button>
```

## DO

- Look at Figma's auto-layout to determine which Every Layout primitive to use
- Map Figma spacing to Utopia tokens
- Map Figma type sizes to Utopia type steps
- Treat Figma's component variants as recipe variants or `data-state` exceptions
- Ask "what layout primitive handles this?" not "how do I recreate these exact pixels?"
- Recognize that Figma's responsive frames are showing ONE behavior of an intrinsic layout
- Communicate with designers about the token scale so Figma values align with Utopia steps

## DON'T

- Translate Figma pixel values 1:1 into code -- map to nearest Utopia token
- Create media query breakpoints because Figma shows mobile/tablet/desktop frames
- Assume Figma's fixed frame width means the code should have fixed width
- Create separate component variants in code for each Figma responsive frame
- Use Figma's exact colors without mapping to design tokens
- Treat Figma as a specification -- treat it as a communication of intent
