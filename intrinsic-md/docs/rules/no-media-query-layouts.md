# No Media Query Layouts

Never use media queries for layout switching. Use intrinsic design patterns that let content and container determine layout.

## DON'T

```css
/* Breakpoint-driven sidebar collapse */
.with-sidebar {
  display: block;
}
@media (min-width: 768px) {
  .with-sidebar {
    display: flex;
  }
}

/* Breakpoint-driven grid columns */
.grid {
  grid-template-columns: 1fr;
}
@media (min-width: 640px) {
  .grid { grid-template-columns: repeat(2, 1fr); }
}
@media (min-width: 1024px) {
  .grid { grid-template-columns: repeat(3, 1fr); }
}
```

## DO

### Intrinsic sidebar (flex-grow: 999 trick)

```css
.with-sidebar {
  display: flex;
  flex-wrap: wrap;
  gap: var(--s1);
}

.with-sidebar > :first-child {
  flex-basis: 20rem;
  flex-grow: 1;
}

.with-sidebar > :last-child {
  flex-basis: 0;
  flex-grow: 999;
  min-inline-size: 50%;
}
```

### Intrinsic grid (auto-fit + minmax)

```css
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(15rem, 100%), 1fr));
  gap: var(--s1);
}
```

### Intrinsic wrapping (flex-wrap + flex-basis)

```css
.cluster {
  display: flex;
  flex-wrap: wrap;
  gap: var(--s1);
}

.cluster > * {
  flex-grow: 1;
  flex-basis: calc((30rem - 100%) * 999);
}
```

## Acceptable Media Query Uses

```css
/* User preferences -- these are fine */
@media (prefers-reduced-motion: reduce) { }
@media (prefers-color-scheme: dark) { }
@media (prefers-contrast: more) { }

/* Print styles -- fine */
@media print { }
```

## Rules

1. Never use `@media (min-width)` or `@media (max-width)` for layout changes
2. Use `flex-wrap` + `flex-basis` for content that should wrap intrinsically
3. Use `auto-fit` + `minmax(min(), 1fr)` for auto-responsive grids
4. Use the `flex-grow: 999` pattern for sidebar layouts
5. Media queries are allowed only for user preference queries and print styles
6. Container queries (`@container`) are acceptable for component-level adaptation
