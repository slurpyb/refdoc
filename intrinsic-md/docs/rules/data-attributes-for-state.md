# Data Attributes for State

Never use CSS classes for component state or variants. Use `data-*` attributes exclusively.

## DON'T

```css
.card.card--reversed { }
.card.card--active { }
.button.is-loading { }
```

```html
<div class="card card--reversed card--active">...</div>
<button class="button is-loading">Submit</button>
```

```javascript
element.classList.add('card--reversed')
element.classList.toggle('is-loading')
```

## DO

```css
.card[data-state="reversed"] { }
.card[data-state="active"] { }
.button[data-loading] { }

/* Multiple independent states use separate attributes */
.card[data-layout="reversed"] { }
.card[data-status="active"] { }
```

```html
<div class="card" data-layout="reversed" data-status="active">...</div>
<button class="button" data-loading>Submit</button>
```

```javascript
element.dataset.layout = 'reversed'
element.dataset.status = 'active'
delete element.dataset.loading
```

## Rules

1. Classes describe what an element IS (block identity, utilities)
2. Data attributes describe what STATE an element is in
3. JavaScript uses `dataset` to read/write state, never `classList` for state
4. Use `data-state` for single-state components, named attributes (`data-layout`, `data-status`) for multi-dimensional state
5. CSS targets state with attribute selectors: `[data-state="value"]`
6. Boolean states use valueless attributes: `data-loading`, `data-open`
