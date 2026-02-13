# Progressive Enhancement

HTML delivers content. CSS enhances presentation. JavaScript enhances behavior. Each layer must work without the layers above it.

## DON'T

```html
<!-- Content invisible without JS -->
<div id="app"></div>

<!-- Form broken without JS -->
<form>
  <input type="email">
  <button type="button" onclick="submitForm()">Submit</button>
</form>

<!-- Navigation requires JS -->
<nav>
  <button onclick="navigate('/about')">About</button>
</nav>

<!-- Browser detection -->
<script>
if (navigator.userAgent.includes('Chrome')) {
  enableFeature()
}
</script>
```

## DO

```html
<!-- Content in HTML -->
<article>
  <h1>Article Title</h1>
  <p>Content is accessible immediately.</p>
</article>

<!-- Form works without JS -->
<form action="/subscribe" method="post">
  <label for="email">Email</label>
  <input type="email" id="email" name="email" required>
  <button type="submit">Subscribe</button>
</form>

<!-- Navigation uses real links -->
<nav>
  <a href="/about">About</a>
</nav>
```

### Feature detection with @supports

```css
/* Base layout */
.grid {
  display: flex;
  flex-wrap: wrap;
}

/* Enhanced with grid if supported */
@supports (display: grid) {
  .grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(min(15rem, 100%), 1fr));
  }
}
```

### Feature detection in JavaScript

```javascript
// Feature detection, not browser detection
if ('IntersectionObserver' in window) {
  lazyLoadImages()
}

if (CSS.supports('container-type', 'inline-size')) {
  enableContainerQueries()
}
```

### Declarative over imperative

```css
/* DO: CSS handles scroll behavior */
html { scroll-behavior: smooth; }
.sticky { position: sticky; inset-block-start: 0; }

/* DON'T: JavaScript for what CSS can do */
```

## Rules

1. HTML must deliver all core content -- readable with CSS and JS disabled
2. Forms must have `action` and `method` attributes -- functional without JS
3. Navigation must use `<a>` elements with real `href` values
4. Use `@supports` to progressively layer modern CSS features
5. Use feature detection (`'feature' in object`), never browser/UA detection
6. Prefer declarative solutions (HTML/CSS) over imperative solutions (JS)
7. JavaScript enhances; it must never be a prerequisite for core functionality
8. Images use `<img>` with `src` and `alt`; lazy loading via `loading="lazy"` attribute
