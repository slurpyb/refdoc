# Liquid Syntax Standards

**Applies to:** `*.liquid` files
**Auto-apply:** When working with Liquid templates

## Overview

This document defines Liquid syntax standards for Shopify theme development, covering valid tags, filters, and coding patterns. Follow these standards to ensure compatibility with Shopify's Liquid implementation.

## Valid Tags with Parameters

### Control Flow

- `if condition` / `endif` - Conditional logic
- `unless condition` / `endunless` - Negative conditional
- `case variable` / `when value` / `endcase` - Switch statement
- `for item in array` / `endfor` - Loop with optional `limit:`, `offset:`

### Variable Assignment

- `assign variable = value` - Create variable
- `capture variable` / `endcapture` - Capture output
- `increment variable` - Add 1 to counter
- `decrement variable` - Subtract 1 from counter

### Template Inclusion

- `render 'snippet-name'` - Include snippet
- `render 'snippet-name', param: value` - With parameters
- `section 'section-name'` - Include section

### Forms

- `form 'cart'` / `endform` - Cart form
- `form 'product'` / `endform` - Product form
- `form 'customer_login'` / `endform` - Login form

### Other Tags

- `paginate collection.products by 12` / `endpaginate` - Paginate results
- `liquid` / `endliquid` - Multiline Liquid block
- `comment` / `endcomment` - Block comments
- `raw` / `endraw` - Output without processing

## Valid Filters

### Array Filters

- `compact` - Remove nil values: `array | compact`
- `concat` - Join arrays: `array | concat: array`
- `find` - Find object: `array | find: property, value`
- `where` - Filter objects: `array | where: property, value`
- `map` - Extract property: `array | map: property`
- `sort` - Sort array: `array | sort`
- `reverse` - Reverse order: `array | reverse`
- `first` - First item: `array | first`
- `last` - Last item: `array | last`
- `size` - Count items: `array | size`

### String Filters

- `escape` - HTML escape: `string | escape`
- `truncate` - Limit length: `string | truncate: 150`
- `handleize` - URL handle: `string | handleize`
- `replace` - Replace text: `string | replace: 'old', 'new'`
- `split` - Split string: `string | split: 'delimiter'`
- `upcase` - Uppercase: `string | upcase`
- `downcase` - Lowercase: `string | downcase`
- `capitalize` - Capitalize: `string | capitalize`

### Money Filters

- `money` - Format price: `price | money`
- `money_with_currency` - With symbol: `price | money_with_currency`
- `money_without_currency` - No symbol: `price | money_without_currency`

### Media Filters

- `image_url` - Responsive image: `image | image_url: width: 800`
- `image_tag` - Complete img tag: `image | image_tag`
- `asset_url` - Theme asset: `'style.css' | asset_url`

## Syntax Rules

- Use `{% liquid %}` for multiline code blocks
- Use `{% # comment %}` for inline comments
- Never invent new filters, tags, or objects
- Follow proper tag closing order (last opened, first closed)
- Use object dot notation: `product.title` not `product['title']`
- Respect object scope and availability

## Inline Variables Pattern

For props that are relatively straightforward, prefer to inline the liquid instead of declaring extra variables. In smaller components it doesn't make a big difference, but in bigger ones it helps not having to scroll up and down to know what is being applied where.

✅ **Do this (inline approach):**

```liquid
<div
  class='component component--{{ settings.style_modifier }}'
  style='
    color: {{ settings.text_color }};
    {% if settings.show_border %}
      border: 1px solid {{ settings.border_color }};
    {% endif %}
  '
>
  <h2>{{ 'sections.component.title' | t }}</h2>

  {{ content | truncate: settings.max_length | default: 200 }}

  <a
    href='{{ link_url }}'
    class='link--{{ settings.link_style | default: 'primary' }}'
  >
    {{ 'general.read_more' | t }}
  </a>
</div>
```

❌ **Don't do this (variable declaration approach):**

```liquid
{% liquid
  assign component_class = 'component component--' | append: settings.style_modifier
  assign text_color = settings.text_color
  assign truncate_length = settings.max_length | default: 200
  assign link_class = 'link--' | append: settings.link_style | default: 'primary'
%}

{% capture component_style %}
  color: {{ text_color }};
  {% if settings.show_border %}
    border: 1px solid {{ settings.border_color }};
  {% endif %}
{% endcapture %}

<div
  class='{{ component_class }}'
  style='{{ component_style }}'
>
  <h2>{{ 'sections.component.title' | t }}</h2>

  {{ content | truncate: truncate_length }}

  <a
    href='{{ link_url }}'
    class='{{ link_class }}'
  >
    {{ 'general.read_more' | t }}
  </a>
</div>
```

### Exceptions to Inline Pattern

Use variables when:
- Liquid filter parameters require string values and complex logic cannot be inlined
- The same complex calculation is used multiple times
- The logic is extremely complex and would harm readability
- You need to build a string incrementally with conditional parts

### Benefits of Inline Approach

- Easier to understand what's being applied where
- No need to scroll up and down to find variable definitions
- Reduces cognitive load in larger components
- Makes the code more maintainable

## Shopify MCP Integration

When working with Liquid files, leverage Shopify MCP tools for validation:

### Initial Setup

```
1. Use mcp__shopify-dev-mcp__learn_shopify_api tool with api: "liquid"
2. Save the conversationId from the response
3. This enables validate_theme() and other Shopify tools
```

### After Editing

```
After editing any .liquid files:
1. Use mcp__shopify-dev-mcp__validate_theme tool
2. Pass absolute theme path and array of modified files
3. Fix any validation errors before proceeding
```

### Example Workflow

```markdown
1. learn_shopify_api(api: "liquid") → Get conversationId
2. Edit product.liquid template
3. validate_theme(
     absoluteThemePath: "/absolute/path/to/theme",
     filesCreatedOrUpdated: ["templates/product.liquid"],
     conversationId: "from-step-1"
   )
4. Review validation results and fix any issues
```

## Common Patterns

### Safe Property Access

```liquid
{% if product.featured_image %}
  {{ product.featured_image | image_url: width: 800 | image_tag }}
{% endif %}
```

### Loop with Index

```liquid
{% for item in cart.items %}
  <div class="cart-item cart-item--{{ forloop.index }}">
    {{ item.title }}
  </div>
{% endfor %}
```

### Translation Keys

Always use translation keys for user-facing text:

```liquid
✅ {{ 'cart.general.continue_shopping' | t }}
❌ Continue Shopping
```

### Conditional Classes

```liquid
<button class="button{% if product.available %} button--available{% endif %}">
  {{ 'products.product.add_to_cart' | t }}
</button>
```

## Best Practices

### Keep Templates Focused

- One template per page type
- Extract reusable logic to snippets
- Use sections for modular content

### Performance Considerations

- Minimize liquid logic in templates
- Use `{% liquid %}` blocks for multi-line logic
- Avoid deep nesting of conditionals

### Readability

- Consistent indentation (2 spaces)
- Meaningful variable names
- Group related logic together
- Comment complex logic

## Related Documentation

- [Sections](sections.md) - Section development standards
- [Blocks](blocks.md) - Theme blocks patterns
- [Snippets](snippets.md) - Snippet development
- [Localization](localization.md) - Translation patterns
- [Schemas](schemas.md) - Schema configuration
