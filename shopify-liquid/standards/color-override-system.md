# Color Override System

## Overview

An elegant, reusable system for overriding color schemes in sections and blocks without code duplication.

## Architecture

### Core Files

- `snippets/color-override.liquid` - The main override engine
- Uses existing `--_` CSS custom property pattern from `color-schemes.liquid`

### Key Features

✅ **Zero Code Duplication** - Single snippet handles all override scenarios  
✅ **Three Override Modes** - Scheme, Selective, Custom  
✅ **Flexible Application** - Works with sections, blocks, any element  
✅ **Performance Optimized** - Only generates CSS for active overrides  
✅ **Theme-Consistent** - Uses existing `--_` fallback pattern

## Usage

### Mode 1: Full Scheme Override

Apply all colors from another scheme (e.g., dark mode):

```liquid
{% capture color_overrides %}
  {% render 'color-override',
    mode: 'scheme',
    source_scheme_id: 'scheme-2'
  %}
{% endcapture %}

<div class="color-scheme-1" style="{{ color_overrides }}">
  <!-- Content inherits overridden colors -->
</div>
```

### Mode 2: Selective Override

Cherry-pick specific properties (perfect for subtle theming):

```liquid
{% capture color_overrides %}
  {% render 'color-override',
    mode: 'selective',
    source_scheme_id: 'scheme-2',
    properties: 'background,foreground,primary'
  %}
{% endcapture %}

<div class="color-scheme-1" style="{{ color_overrides }}">
  <!-- Only background, foreground, and primary are overridden -->
</div>
```

**Available Properties:**

- `background`, `foreground`, `foreground_heading`
- `primary`, `primary_hover`, `border`, `shadow`
- `primary_button_text`, `primary_button_background`, `primary_button_border`
- `primary_button_hover_text`, `primary_button_hover_background`, `primary_button_hover_border`
- `secondary_button_*` (same pattern)
- `input_background`, `input_text_color`, `input_border_color`, `input_hover_background`
- `variant_*` and `selected_variant_*` properties

### Mode 3: Custom Colors

Use custom color picker values:

```liquid
{% capture color_overrides %}
  {% render 'color-override',
    mode: 'custom',
    custom_colors: section.settings
  %}
{% endcapture %}

<div class="color-scheme-1" style="{{ color_overrides }}">
  <!-- Uses custom colors from settings -->
</div>
```

**Settings naming convention:** `{property}__override`  
Example: `background_color__override`, `foreground_color__override`

## Real-World Examples

### Light/Dark Mode Toggle

```liquid
{%- comment -%}
  Section schema has:
  - color_scheme: scheme-1 (light)
  - color_scheme_dark: scheme-2 (dark)
  - enable_dark_mode: checkbox
{%- endcomment -%}

{% if section.settings.enable_dark_mode %}
  {% capture dark_mode_overrides %}
    {% render 'color-override',
      mode: 'scheme',
      source_scheme_id: section.settings.color_scheme_dark
    %}
  {% endcapture %}

  <div class="color-{{ section.settings.color_scheme }}" style="{{ dark_mode_overrides }}">
    <!-- Light scheme with dark mode overrides applied -->
  </div>
{% else %}
  <div class="color-{{ section.settings.color_scheme }}">
    <!-- Standard light scheme -->
  </div>
{% endif %}
```

### Media Query Dark Mode

```html
<style>
  @media (prefers-color-scheme: dark) {
    .auto-dark-mode {
      {% render 'color-override',
        mode: 'scheme',
        source_scheme_id: 'scheme-2',
        output_format: 'inline'
      %}
    }
  }
</style>

<div class="color-scheme-1 auto-dark-mode">
  <!-- Automatically switches to dark colors based on OS preference -->
</div>
```

### Accent Color Override

```liquid
{% capture accent_override %}
  {% render 'color-override',
    mode: 'selective',
    source_scheme_id: settings.accent_color_scheme,
    properties: 'primary,primary_hover,primary_button_background'
  %}
{% endcapture %}

<div class="color-scheme-1" style="{{ accent_override }}">
  <!-- Base scheme with custom accent colors -->
</div>
```

### Block-Level Override

```liquid
{% for block in section.blocks %}
  {% if block.settings.override_colors %}
    {% capture block_overrides %}
      {% render 'color-override',
        mode: 'custom',
        custom_colors: block.settings
      %}
    {% endcapture %}

    <div {{ block.shopify_attributes }}
         class="color-{{ section.settings.color_scheme }}"
         style="{{ block_overrides }}">
      {{ block.settings.content }}
    </div>
  {% endif %}
{% endfor %}
```

## Settings Schema Examples

### Full Scheme Override Setting

```json
{
  "type": "color_scheme",
  "id": "color_scheme",
  "label": "Base color scheme",
  "default": "scheme-1"
},
{
  "type": "checkbox",
  "id": "enable_dark_mode",
  "label": "Enable dark mode override",
  "default": false
},
{
  "type": "color_scheme",
  "id": "color_scheme_dark",
  "label": "Dark mode scheme",
  "default": "scheme-2",
  "info": "Used when dark mode is enabled",
  "visible_if": "{{ section.settings.enable_dark_mode }}"
}
```

### Selective Override Setting

```json
{
  "type": "checkbox",
  "id": "customize_accent",
  "label": "Customize accent color",
  "default": false
},
{
  "type": "color_scheme",
  "id": "accent_scheme",
  "label": "Accent color scheme",
  "info": "Only primary and button colors will be used",
  "visible_if": "{{ section.settings.customize_accent }}"
}
```

### Custom Color Override Setting

```json
{
  "type": "checkbox",
  "id": "override_background",
  "label": "Custom background color",
  "default": false
},
{
  "type": "color",
  "id": "background_color__override",
  "label": "Background",
  "alpha": true,
  "visible_if": "{{ section.settings.override_background }}"
}
```

## How It Works

### The `--_` Pattern

Your existing `color-schemes.liquid` defines colors like:

```css
.color-scheme-1 {
  --color-background: var(--_color-background, rgb(255, 255, 255));
  --color-foreground: var(--_color-foreground, rgb(0, 0, 0));
}
```

The override system injects `--_` prefixed variables:

```css
<div style="--_color-background: rgb(0, 0, 0); --_color-foreground: rgb(255, 255, 255);">
```

Result: Colors fall through the override to the custom values!

### Performance

- No JavaScript required
- CSS-only solution using native CSS custom properties
- Override styles only generated when needed
- No global style pollution

## Migration from Old System

### Before (Manual Override)

```liquid
{% assign custom_color_styles = '' %}
{% if section.settings.background_color__override != blank %}
  {% assign custom_color_styles = custom_color_styles | append: '--_background_color: ' | append: section.settings.background_color__override | append: '; ' %}
{% endif %}
{% if section.settings.foreground_color__override != blank %}
  {% assign custom_color_styles = custom_color_styles | append: '--_foreground_color: ' | append: section.settings.foreground_color__override | append: '; ' %}
{% endif %}
<!-- Repeat for 30+ colors... -->
```

### After (Color Override System)

```liquid
{% capture color_overrides %}
  {% render 'color-override', mode: 'custom', custom_colors: section.settings %}
{% endcapture %}
```

## Best Practices

1. **Use Scheme Override for complete theme variations** (light/dark, high contrast)
2. **Use Selective Override for accent colors** (brand colors, CTAs)
3. **Use Custom Override for one-off customizations** (hero sections, special promos)
4. **Combine with media queries** for automatic dark mode
5. **Apply to parent containers** - child elements inherit automatically

## Troubleshooting

### Override not applying?

- Ensure parent has the base color scheme class (`color-scheme-1`)
- Check that override styles are in the `style` attribute
- Verify CSS custom property names match (use browser DevTools)

### Colors flickering?

- Override styles should be inline, not in separate `<style>` tags
- Avoid applying overrides to same element multiple times

### Performance concerns?

- System only generates CSS for active overrides
- Consider using `output_format: 'class'` for repeated patterns
- Inline styles are optimal for unique, per-element overrides
