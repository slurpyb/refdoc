# Pipeline

The full flow from design intent in Figma to production delivery in Shopify Liquid.

## End-to-End Flow

```
Figma (design intent)
  ↓ Map to Utopia tokens + Every Layout primitives
Astro (build environment)
  ↓ .astro components = HTML structure
  ↓ Panda CSS = tokens, recipes, patterns (CUBE layers)
  ↓ Web Components = portable layout primitives
  ↓ React islands = interactive enhancement (client:*)
  ↓ Compiles to HTML + CSS + minimal JS
Shopify Liquid (production delivery)
  ↓ Web Components work as-is (custom HTML elements)
  ↓ Panda CSS ships as compiled stylesheet
  ↓ Utopia tokens ship as CSS custom properties
  ↓ Core content works without JavaScript
```

## Progressive Enhancement Across the Stack

```
Resilient WD Layer → Astro              → Shopify Liquid
──────────────────────────────────────────────────────────
HTML (core)        → .astro components  → Liquid templates
CSS (enhance)      → Panda CSS output   → Compiled stylesheet
JS (enhance)       → React islands      → Vanilla JS / Web Components
```

Each layer is independent. Remove JS and CSS+HTML still works. Remove CSS and HTML still works.

## CUBE CSS Layers Across Tools

```
CUBE Layer    → Tool                           → Ships As
──────────────────────────────────────────────────────────────
CSS (global)  → Panda globalCss + Utopia       → utopia-tokens.css + panda-reset.css
Composition   → Web Components + Panda patterns → layout-primitives.js + pattern classes
Utility       → Panda atomic classes            → Compiled in panda-output.css
Block         → Panda config recipes            → Compiled in panda-output.css
Exception     → data-state attributes           → HTML attributes (no CSS file needed)
Grouping      → [ ] convention                  → Class strings in .astro and .liquid
```

## What Each Tool Owns

### Figma
- Design intent and visual communication
- Spacing and type values (mapped to Utopia tokens)
- Component variants (mapped to recipes and data-state)
- Layout relationships (mapped to Every Layout primitives)

### Utopia
- Fluid type scale (`--step--2` to `--step-5`)
- Fluid space scale (`--space-3xs` to `--space-3xl`)
- Space pairs for fluid ranges (`--space-s-l`)
- The single source of truth for all sizing values

### Panda CSS
- Global reset and base styles (CUBE CSS layer)
- Design tokens mapped from Utopia (via `preset-fluid`)
- Config recipes for component styles (CUBE Block layer)
- Patterns for composition (`stack`, `grid`, `flex`, `wrap`)
- Atomic utility classes from tokens (CUBE Utility layer)

### Web Components
- Every Layout primitives (`stack-l`, `sidebar-l`, `grid-l`, `cluster-l`, `center-l`, `cover-l`)
- Portable between Astro and Liquid (the bridge layer)
- Layout composition only, no visual styling

### Astro
- Build environment and dev server
- `.astro` components for HTML-first structure
- Content Collections for structured content
- React islands for interactive enhancement (`client:*`)
- Server islands for dynamic content (`server:defer`)
- Static site generation / server-side rendering

### React
- Interactive islands only (forms, search, cart, carousels)
- Always behind a `client:*` directive in Astro
- Never shipped to Shopify Liquid

### Shopify Liquid
- Production delivery layer
- Liquid templates consume compiled HTML+CSS
- Web Components work as native custom elements
- Vanilla JS for minimal interactivity
- Shopify asset pipeline serves compiled stylesheets

## Build Artifacts

What Astro/Panda produces and what Liquid consumes:

```
Build Output                    → Liquid Asset
───────────────────────────────────────────────
dist/utopia-tokens.css          → assets/utopia-tokens.css
dist/panda-output.css           → assets/panda-output.css
dist/layout-primitives.js       → assets/layout-primitives.js
dist/enhancements.js            → assets/enhancements.js (vanilla JS)
```

### Liquid Theme Layout

```liquid
{%- comment -%} layout/theme.liquid {%- endcomment -%}
<!DOCTYPE html>
<html lang="{{ request.locale.iso_code }}">
<head>
  {{ 'utopia-tokens.css' | asset_url | stylesheet_tag }}
  {{ 'panda-output.css' | asset_url | stylesheet_tag }}
</head>
<body>
  {{ content_for_header }}
  {{ content_for_layout }}

  <script src="{{ 'layout-primitives.js' | asset_url }}" defer></script>
  <script src="{{ 'enhancements.js' | asset_url }}" defer></script>
</body>
</html>
```

## Decision Matrix: Where Does This Go?

```
Is it layout structure?
  YES → Web Component (works in Astro + Liquid)

Is it visual styling (colors, fonts, borders)?
  YES → Panda CSS recipe (compiled to stylesheet)

Is it spacing or typography sizing?
  YES → Utopia token (CSS custom property)

Is it interactive behavior?
  YES → Does it need complex state management?
    YES → React island in Astro (NOT shipped to Liquid)
    NO  → Vanilla JS with data-state attributes (works in Liquid)

Is it content structure?
  YES → .astro component (build) or Liquid template (delivery)

Is it a runtime state change?
  YES → data-state attribute (exception layer)
```

## DO

- Keep each tool focused on its layer -- no overlap
- Build everything portable-first: if it can not work in Liquid, reconsider the approach
- Test the Liquid output with JS disabled to verify progressive enhancement
- Ship the minimum JS necessary -- layout primitives and vanilla enhancements only
- Use the Utopia-to-Panda pipeline as the single path for all sizing tokens
- Compile Panda output as a static CSS file for Shopify's asset pipeline

## DON'T

- Use React in Liquid -- it is an Astro-only concern
- Duplicate token values across tools -- Utopia is the single source, Panda consumes it
- Build components that only work in Astro -- Web Components must bridge to Liquid
- Ship Astro's runtime or framework code to Shopify
- Use Panda's runtime `css()` calls in production Liquid templates
- Create separate styling systems for Astro and Liquid -- one compiled stylesheet serves both
