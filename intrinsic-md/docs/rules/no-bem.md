# No BEM Syntax

Use CUBE CSS naming: blocks own a namespace, descendants are styled via selectors within that namespace. Never use BEM's `__element` or `--modifier` conventions.

## DON'T

```css
/* BEM element selectors */
.card__title { }
.card__body { }
.card__footer { }

/* BEM modifier selectors */
.card--featured { }
.card__title--large { }
```

```html
<div class="card card--featured">
  <h2 class="card__title card__title--large">Title</h2>
  <div class="card__body">Content</div>
</div>
```

## DO

Use descendant selectors or element selectors scoped to the block namespace. Use data attributes for variants.

```css
.card { }
.card .title { }
.card h2 { }
.card .body { }

.card[data-variant="featured"] { }
.card[data-variant="featured"] h2 { }
```

```html
<div class="card" data-variant="featured">
  <h2>Title</h2>
  <div class="body">Content</div>
</div>
```

## Rules

1. Block classes are single words or kebab-case: `.card`, `.site-header`
2. Child elements use descendant selectors: `.card h2`, `.card .title`
3. Never join block and element with `__`
4. Never join block and modifier with `--`
5. Variants and state go on data attributes, not class modifiers
6. Keep block CSS skeletal -- 80-100 lines maximum
