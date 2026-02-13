# Generate Shopify Snippet

Generate a new Shopify theme snippet following project standards.

Ask the user for:
1. Snippet name (e.g., "product-card", "icon", "price")
2. What it should render
3. What parameters it accepts

## Requirements

### File Structure
Create `./snippets/{name}.liquid` with this structure:
1. `{% doc %}` tag (REQUIRED) with description, all `@param` entries, and `@example`
2. Parameter defaults using `| default:` filter
3. HTML markup
4. `{% stylesheet %}` tag with scoped CSS
5. Optionally `{% javascript %}` tag

### Doc Tag (Required, Must Be First)
```liquid
{% doc %}
  Description of the snippet.

  @param {type} name - Description
  @param {type} [optional_name] - Description with default

  @example
  {% render '{name}', param: value %}
{% enddoc %}
```

Valid `@param` types: `string`, `number`, `boolean`, `object`, `image`, `collection`, `product`

### Rendering
Snippets are rendered via `{% render %}` with named parameters:
```liquid
{% render 'snippet-name', product: product, show_vendor: true %}
```

### Liquid Rules
- Snippets have isolated scope -- they cannot access variables from the parent
- They CAN access global objects (shop, settings, routes, etc.)
- Use `| default:` for all optional parameters
- Prefer inline Liquid over excessive `{% assign %}`
- `{{ 'key' | t }}` for all user-facing text

### CSS Rules
- BEM naming scoped to the snippet
- CSS variables for any values that might change
- Use logical properties
- No ID selectors, no `!important`

### Example
```liquid
{% doc %}
  Renders a product card.

  @param {product} product - The product to display
  @param {boolean} [show_vendor] - Show vendor name
  @param {string} [image_ratio] - Image aspect ratio

  @example
  {% render 'product-card', product: product, show_vendor: true %}
{% enddoc %}

<div class="product-card">
  {% if product.featured_image %}
    <div class="product-card__image" style="--ratio: {{ image_ratio | default: 'auto' }}">
      {{ product.featured_image | image_url: width: 600 | image_tag: loading: 'lazy' }}
    </div>
  {% endif %}

  <div class="product-card__info">
    <h3 class="product-card__title">{{ product.title | escape }}</h3>
    {% if show_vendor %}
      <p class="product-card__vendor">{{ product.vendor | escape }}</p>
    {% endif %}
    <p class="product-card__price">{{ product.price | money }}</p>
  </div>
</div>

{% stylesheet %}
  .product-card {
    display: flex;
    flex-direction: column;
    gap: var(--space-sm, 1rem);
  }

  .product-card__image {
    aspect-ratio: var(--ratio, auto);
    overflow: hidden;
  }

  .product-card__image img {
    width: 100%;
    height: 100%;
    object-fit: cover;
  }
{% endstylesheet %}
```

Also create corresponding locale keys in `./locales/en.default.json` if it exists.
