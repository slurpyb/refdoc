# Materials

HTML for structure, CSS for presentation. Keep them loosely coupled. Both languages are designed to handle errors gracefully.

## Principles

### Browsers ignore what they don't understand

HTML: unknown elements are ignored, content inside them is still displayed. CSS: unknown selectors, properties, or values are skipped. The browser never throws an error or stops parsing. This is the foundational resilience mechanism of the web.

```html
<marklar>this text still displays</marklar>
```

```css
marklar {
    marklar: marklar;
    /* silently ignored, parsing continues */
}
```

### This enables incremental adoption of new features

You can use new HTML elements and CSS properties immediately, without waiting for universal browser support. Older browsers will simply ignore what they don't understand. You don't need polyfills for progressive visual enhancements.

```html
<main>this text will display in any browser</main>
```

### Material honesty

Borrowed from architecture: one material should not be used as a substitute for another. Using `TABLE` elements for layout is materially dishonest. Using CSS for presentation is materially honest. Using `border-radius` instead of background image hacks for rounded corners is materially honest.

> Using CSS for presentation is materially honest -- that's the intended use of CSS. It also allows HTML to be materially honest.

### Separation of concerns through loose coupling

Structure (HTML) and presentation (CSS) should be separate files with minimal dependencies. A single HTML document should be styleable in many different ways (as demonstrated by CSS Zen Garden). Tightly-coupled systems are fragile. Loosely-coupled systems are resilient.

> In a tightly-coupled system, each part can make assumptions about other parts. These systems can be designed quite quickly, but at a price. They lack resilience.

### Websites don't need to look the same in every browser

Some people will see rounded corners. Others won't. And that's okay. Visual differences across browsers are a feature, not a bug.

## For code

- Use HTML elements for their semantic meaning, not their default appearance
- Put all presentation in CSS, not in HTML attributes or inline styles
- Use new CSS features freely; browsers that don't support them will skip them harmlessly
- Never fake a CSS feature with extra markup and images when you can wait for or use the real property
- Keep HTML and CSS loosely coupled through class and element selectors, not deep structural dependencies
