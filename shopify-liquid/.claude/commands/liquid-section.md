# Generate Shopify Section

Generate a new Shopify theme section following project standards.

Ask the user for:
1. Section name (e.g., "featured-collection", "hero-banner")
2. What the section should do
3. What settings merchants should be able to configure

## Requirements

Follow these rules from the project standards:

### File Structure
Create `./sections/{name}.liquid` with this structure:
1. Liquid logic (using `{% liquid %}` blocks)
2. HTML markup with semantic elements
3. `{% stylesheet %}` tag with scoped CSS
4. `{% schema %}` tag with valid JSON

### Schema Rules
- `name` MUST use translation key: `"t:sections.{name}.name"`
- All `label` values MUST use `t:` prefix translation keys
- Setting `id` values MUST be snake_case
- Include `"blocks": [{"type": "@theme"}]` to accept theme blocks
- Include `"presets"` array so merchants can add the section
- Use `{% content_for 'blocks' %}` to render child blocks

### CSS Rules
- BEM naming: `.{section-name}`, `.{section-name}__element`, `.{section-name}--modifier`
- Pass settings via inline `style` attribute as CSS variables
- Never hardcode colors -- use color scheme variables
- Use logical properties (`padding-inline`, `margin-block`)
- Mobile-first with `@media screen and (min-width: ...)` breakpoints
- Max specificity `0 1 0` (single class selectors)
- No nesting beyond first level except media queries

### Liquid Rules
- Prefer inlining Liquid expressions over `{% assign %}` variables
- Use `{{ 'key' | t }}` for all user-facing text
- No Liquid inside `{% stylesheet %}` or `{% javascript %}` tags
- Use inline `style` attributes for per-instance CSS variable values

### Example Output Structure
```liquid
<section
  class="section-name"
  style="
    --padding-top: {{ section.settings.padding_top }}px;
    --padding-bottom: {{ section.settings.padding_bottom }}px;
  "
>
  <div class="section-name__content">
    {% content_for 'blocks' %}
  </div>
</section>

{% stylesheet %}
  .section-name {
    padding-block-start: var(--padding-top, 40px);
    padding-block-end: var(--padding-bottom, 40px);
  }

  .section-name__content {
    display: grid;
    gap: var(--space-md);
  }
{% endstylesheet %}

{% schema %}
{
  "name": "t:sections.section_name.name",
  "blocks": [{ "type": "@theme" }],
  "settings": [
    {
      "type": "range",
      "id": "padding_top",
      "label": "t:settings.padding_top",
      "min": 0,
      "max": 100,
      "default": 40,
      "unit": "px"
    },
    {
      "type": "range",
      "id": "padding_bottom",
      "label": "t:settings.padding_bottom",
      "min": 0,
      "max": 100,
      "default": 40,
      "unit": "px"
    }
  ],
  "presets": [
    {
      "name": "t:sections.section_name.name"
    }
  ]
}
{% endschema %}
```

Also create the corresponding locale keys in `./locales/en.default.json` if it exists.
