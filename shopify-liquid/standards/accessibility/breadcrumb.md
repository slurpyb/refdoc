# Breadcrumb Accessibility

**Applies to:** `*.vue`, `*.jsx`, `*.tsx`, `*.html`, `*.php`, `*.js`, `*.ts`, `*.liquid`
**Auto-apply:** No

Ensures breadcrumb components follow WCAG compliance and WAI-ARIA Breadcrumb Pattern specifications.

## Required ARIA Attributes

- **aria-label/aria-labelledby:** On navigation element to describe the breadcrumb trail
- **aria-current="page":** On the current page link or element
- **role="navigation":** Implicit on nav element, but can be explicit if needed

## Structure Requirements

- Use `<nav>` element as container
- Use ordered list (`<ol>`) for breadcrumb items
- Use list items (`<li>`) for each breadcrumb level
- Current page should be the last item in the list
- Use appropriate heading level for the breadcrumb container

## Implementation Pattern

```html
<nav aria-label="Breadcrumb">
  <ol class="breadcrumb">
    <li class="breadcrumb-item">
      <a href="/">Home</a>
    </li>
    <li class="breadcrumb-item">
      <a href="/products">Products</a>
    </li>
    <li
      class="breadcrumb-item"
      aria-current="page"
    >
      <a href="/products/electronics">Electronics</a>
    </li>
  </ol>
</nav>
```

## Testing Checklist

- [ ] Verify navigation landmark is present and properly labeled
- [ ] Confirm ordered list structure is used
- [ ] Check aria-current is present on current page
- [ ] Test with screen readers to ensure proper announcement
- [ ] Verify visual hierarchy is clear and consistent
- [ ] Ensure all links are keyboard accessible
- [ ] Check color contrast meets WCAG requirements
