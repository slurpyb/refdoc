# Generate Shopify Block

Generate a new Shopify theme block following project standards.

Ask the user for:
1. Block name (e.g., "text", "image-with-text", "testimonial")
2. What the block should render
3. What settings merchants should configure

## Requirements

### File Structure
Create `./blocks/{name}.liquid` with this structure:
1. `{% doc %}` tag with description, `@param` entries (if statically rendered), and `@example`
2. HTML markup with `{{ block.shopify_attributes }}` on root element
3. `{% stylesheet %}` tag with scoped BEM CSS
4. `{% schema %}` tag with valid JSON

### Doc Tag (Required)
```liquid
{% doc %}
  Description of what this block renders.

  @example
  {% content_for 'block', type: '{name}', id: '{name}' %}
{% enddoc %}
```

### Schema Rules
- `name` MUST use translation key: `"t:blocks.{name}.name"`
- All `label` values use `t:` prefix translation keys
- Setting `id` values MUST be snake_case
- Include `"presets"` so merchants can add the block
- For container blocks: `"blocks": [{"type": "@theme"}]` and `{% content_for 'blocks' %}`

### Root Element
MUST include `{{ block.shopify_attributes }}` for theme editor functionality:
```liquid
<div class="block-name" {{ block.shopify_attributes }}>
  ...
</div>
```

### CSS Rules
- Pass settings as CSS variables via inline `style` attribute
- BEM naming scoped to the block
- Use logical properties
- Never hardcode colors

### Liquid Rules
- Prefer inline Liquid over `{% assign %}`
- `{{ 'key' | t }}` for all text
- No Liquid inside `{% stylesheet %}` or `{% javascript %}`

Also create corresponding locale keys in `./locales/en.default.json` if it exists.
