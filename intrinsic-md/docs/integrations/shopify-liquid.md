# Shopify Liquid

Everything built in Astro/Panda must compile to portable HTML+CSS that works in Liquid templates without framework dependencies.

## Principle Mapping

| Principle | Liquid Implementation |
|-----------|----------------------|
| Progressive enhancement | Core content works as HTML+CSS, JS enhances |
| HTML first | Liquid templates output real HTML documents |
| Declarative over imperative | Liquid is declarative templating, not imperative code |
| Data attributes for state | `data-state` drives interactive states, not JS-created DOM |

## What Survives Delivery

Everything built in the Astro/Panda stack ships to Liquid as compiled assets:

```
Built in Astro/Panda          → Delivered in Liquid
────────────────────────────────────────────────────
Web Components (stack-l, etc.) → Same custom elements (just HTML)
Panda recipe classes           → Compiled CSS stylesheet
Panda token values             → CSS custom properties in stylesheet
Utopia fluid tokens            → CSS custom properties in stylesheet
data-state attributes          → Same HTML attributes
React islands                  → DO NOT ship to Liquid
Astro client:* directives      → DO NOT ship to Liquid
```

## Liquid Template Structure

### Section Template with CUBE Grouping

```liquid
{%- comment -%} sections/featured-collection.liquid {%- endcomment -%}

<section
  class="featured-collection"
  data-section-id="{{ section.id }}"
  data-state="{{ section.settings.state | default: 'default' }}"
>
  <center-l max="80rem" gutters="var(--space-m)">
    <stack-l space="var(--space-l-xl)">

      <h2 class="featured-collection__heading" style="font-size: var(--step-3);">
        {{ section.settings.heading }}
      </h2>

      <grid-l min="18rem" space="var(--space-m)">
        {%- for product in collections[section.settings.collection].products limit: section.settings.limit -%}
          {%- render 'product-card', product: product -%}
        {%- endfor -%}
      </grid-l>

    </stack-l>
  </center-l>
</section>
```

### Snippet with Panda Recipe Classes

```liquid
{%- comment -%} snippets/product-card.liquid {%- endcomment -%}

<article
  class="card card--prominence_default"
  data-state="{{ product.available | ternary: 'available', 'sold-out' }}"
>
  <stack-l space="var(--space-s)">
    <img
      src="{{ product.featured_image | image_url: width: 600 }}"
      alt="{{ product.featured_image.alt | escape }}"
      width="600"
      height="{{ 600 | divided_by: product.featured_image.aspect_ratio | round }}"
      loading="lazy"
    >
    <h3 style="font-size: var(--step-1);">
      <a href="{{ product.url }}">{{ product.title }}</a>
    </h3>
    <p style="font-size: var(--step-0);">{{ product.price | money }}</p>
  </stack-l>
</article>
```

### data-state for Interactive Enhancement

```liquid
{%- comment -%} snippets/add-to-cart.liquid {%- endcomment -%}

<form
  class="add-to-cart"
  action="/cart/add"
  method="post"
  data-state="idle"
>
  <input type="hidden" name="id" value="{{ variant.id }}">
  <button type="submit" class="button">
    <span data-state-text="idle">Add to cart</span>
    <span data-state-text="loading" hidden>Adding...</span>
    <span data-state-text="success" hidden>Added</span>
  </button>
</form>
```

```javascript
// Vanilla JS enhancement (not React)
document.querySelectorAll('.add-to-cart').forEach(form => {
  form.addEventListener('submit', async (e) => {
    e.preventDefault()
    form.dataset.state = 'loading'

    try {
      const response = await fetch('/cart/add.js', {
        method: 'POST',
        body: new FormData(form),
      })
      form.dataset.state = response.ok ? 'success' : 'error'
    } catch {
      form.dataset.state = 'error'
    }
  })
})
```

The form works without JS (standard form submission). JS enhances it with async behavior and state feedback.

## Shipping CSS Assets

### Panda CSS Compiled Stylesheet

```liquid
{%- comment -%} layout/theme.liquid {%- endcomment -%}

{{ 'utopia-tokens.css' | asset_url | stylesheet_tag }}
{{ 'panda-output.css' | asset_url | stylesheet_tag }}
{{ 'layout-primitives.css' | asset_url | stylesheet_tag }}
```

### Web Component Registration

```liquid
{%- comment -%} layout/theme.liquid - load layout primitives {%- endcomment -%}

<script src="{{ 'layout-primitives.js' | asset_url }}" defer></script>
```

The `defer` attribute ensures components register after HTML parsing. Since layout primitives use CSS for layout, content is visible even before JS executes.

## DO

- Use Web Components as the portable component layer between Astro and Liquid
- Ship Utopia CSS custom properties as a global stylesheet
- Ship Panda-generated CSS (recipes, tokens) as compiled stylesheets
- Use CUBE class grouping in Liquid section/snippet templates
- Use `data-state` attributes for interactive states (JS enhances, does not create)
- Test that core content/functionality works with CSS only, no JS
- Use Liquid's `render` tag for snippet composition (mirrors component composition)
- Use `loading="lazy"` on images and `defer` on scripts

## DON'T

- Rely on React hydration in Liquid -- React is for Astro dev only
- Use Astro-specific features (`client:*`, `server:defer`) in Liquid templates
- Inline JavaScript for core functionality -- Liquid pages need to work as HTML+CSS
- Use Panda's `css()` function calls in Liquid -- use the compiled class names
- Forget that Shopify has its own asset pipeline -- CSS must be self-contained
- Create JS-dependent navigation or content display
- Use framework-specific class name formats that might change between builds
