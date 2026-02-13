# Logical Properties

Never use physical direction properties. Use logical (flow-relative) properties for writing-direction-agnostic CSS.

## DON'T

```css
.card {
  margin-top: var(--s1);
  margin-bottom: var(--s2);
  padding-left: var(--s0);
  padding-right: var(--s0);
  max-width: 60ch;
  width: 100%;
  height: auto;
  top: 0;
  left: 0;
  border-bottom: 1px solid var(--color-border);
  text-align: left;
  float: left;
}
```

## DO

```css
.card {
  margin-block-start: var(--s1);
  margin-block-end: var(--s2);
  padding-inline: var(--s0);
  max-inline-size: 60ch;
  inline-size: 100%;
  block-size: auto;
  inset-block-start: 0;
  inset-inline-start: 0;
  border-block-end: 1px solid var(--color-border);
  text-align: start;
  float: inline-start;
}
```

## Property Map

| Physical | Logical |
|----------|---------|
| `width` | `inline-size` |
| `height` | `block-size` |
| `max-width` | `max-inline-size` |
| `min-height` | `min-block-size` |
| `margin-top` | `margin-block-start` |
| `margin-bottom` | `margin-block-end` |
| `margin-left` / `margin-right` | `margin-inline-start` / `margin-inline-end` |
| `padding-top` / `padding-bottom` | `padding-block` (shorthand) |
| `padding-left` / `padding-right` | `padding-inline` (shorthand) |
| `top` | `inset-block-start` |
| `right` | `inset-inline-end` |
| `bottom` | `inset-block-end` |
| `left` | `inset-inline-start` |
| `border-top` | `border-block-start` |
| `border-right` | `border-inline-end` |
| `text-align: left` | `text-align: start` |
| `text-align: right` | `text-align: end` |
| `float: left` | `float: inline-start` |

## Rules

1. Never use `top`, `right`, `bottom`, `left` -- use `inset-block-*` / `inset-inline-*`
2. Never use `width` / `height` -- use `inline-size` / `block-size`
3. Never use `margin-top` etc. -- use `margin-block-start` etc.
4. Use shorthands where both sides are equal: `padding-inline`, `margin-block`
5. Use `start` / `end` instead of `left` / `right` for `text-align` and `float`
6. `inset: 0` is acceptable as a shorthand for all four inset properties
