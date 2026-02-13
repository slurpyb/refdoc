# Composition Over Components

Compose layouts from reusable primitives. Never create monolithic component CSS that handles its own layout context.

## DON'T

```css
/* Monolithic component handling its own layout */
.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(15rem, 100%), 1fr));
  gap: 1.5rem;
  padding: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}

.card-grid .card {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  padding: 1.5rem;
}
```

## DO

Compose from layout primitives; blocks handle only context-specific styling.

```html
<div class="center">
  <div class="grid">
    <article class="card">
      <div class="stack">
        <h2>Title</h2>
        <p>Description</p>
      </div>
    </article>
  </div>
</div>
```

```css
/* Layout primitives (composition layer) */
.stack > * + * { margin-block-start: var(--s1); }
.grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(15rem, 100%), 1fr)); gap: var(--s1); }
.center { max-inline-size: var(--measure); margin-inline: auto; }

/* Block (context-specific styling only) */
.card {
  background: var(--color-surface);
  border-radius: var(--radius);
  padding: var(--s0);
}
```

## Layout Primitives

| Primitive | Purpose |
|-----------|---------|
| **Stack** | Vertical flow with consistent spacing (`> * + *`) |
| **Box** | Padding and border container |
| **Center** | Horizontally centered max-width container |
| **Cluster** | Horizontally wrapping items with gap |
| **Sidebar** | Two-panel layout with intrinsic wrapping |
| **Switcher** | Horizontal-to-vertical switch at threshold |
| **Grid** | Auto-responsive grid with `auto-fit` + `minmax` |
| **Cover** | Vertically centered hero with header/footer |
| **Frame** | Cropped media container with aspect ratio |
| **Reel** | Horizontal overflow scrolling strip |
| **Imposter** | Absolutely positioned overlay element |

## Rules

1. Layout primitives handle spatial relationships (spacing, alignment, flow)
2. Blocks handle visual styling only (color, typography, borders, backgrounds)
3. Blocks must be skeletal: 80-100 lines of CSS maximum
4. Never put `display: grid`, `display: flex`, `gap`, or `margin` in block CSS for layout purposes
5. Compose primitives by nesting: Stack inside Sidebar inside Center
6. Each primitive does one layout job and does it well
7. Primitives use custom properties for configuration (`--space`, `--measure`, `--threshold`)
