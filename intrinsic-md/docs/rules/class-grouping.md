# Class Grouping

Always organize HTML classes with delimiters to visually separate concerns. Use `[ ]` brackets or `|` pipes to group by purpose.

## DON'T

```html
<!-- Ungrouped class soup -->
<article class="card flow text-1 bg-surface pad-0 radius-1 featured">
  <h2 class="text-2 font-bold color-primary weight-bold">Title</h2>
</article>

<!-- State mixed into classes -->
<div class="card reversed active bg-surface pad-1">...</div>
```

## DO

### Bracket grouping

```html
<!-- [ block ] [ utilities ] [ design tokens ] -->
<article class="[ card ] [ flow ] [ text-1 bg-surface pad-0 radius-1 ]" data-variant="featured">
  <h2 class="[ card-title ] [ text-2 weight-bold ] [ color-primary ]">Title</h2>
</article>
```

### Pipe grouping

```html
<!-- block | utilities | design tokens -->
<article class="card | flow | text-1 bg-surface pad-0 radius-1" data-variant="featured">
  <h2 class="card-title | text-2 weight-bold | color-primary">Title</h2>
</article>
```

### Full example with state

```html
<div
  class="[ card ] [ flow sidebar ] [ pad-1 bg-surface ]"
  data-layout="reversed"
  data-status="active"
>
  <img class="[ card-image ] [ frame ]" src="photo.jpg" alt="Description">
  <div class="[ card-body ] [ stack ] [ gap-0 ]">
    <h2 class="[ card-title ] [ text-2 weight-bold ]">Title</h2>
    <p>Content here.</p>
  </div>
</div>
```

## Class Order

1. **Primary block** -- the component identity (e.g., `card`)
2. **Composition / layout primitives** -- layout context (e.g., `flow`, `stack`, `sidebar`)
3. **Standard utilities** -- reusable helpers (e.g., `visually-hidden`, `weight-bold`)
4. **Design token utilities** -- spacing, color, typography tokens (e.g., `pad-1`, `bg-surface`, `text-2`)

## Rules

1. Pick one delimiter style (`[ ]` or `|`) per project and use it consistently
2. Group order: block | composition | utilities | design tokens
3. State and variants go on `data-*` attributes, never in the class list
4. Every element with more than two classes should use grouping
5. Single-class elements need no delimiters: `class="stack"` is fine
6. The primary block class always comes first
