# Validate or Generate Theme Settings Schema

Validate or generate `config/settings_schema.json` -- the global theme settings file.

## Structure

`config/settings_schema.json` is a JSON **array** of objects. The first item must be `theme_info` metadata. All subsequent items are setting categories with a `name` and `settings` array.

```json
[
  {
    "name": "theme_info",
    "theme_name": "My Theme",
    "theme_version": "1.0.0",
    "theme_author": "Author",
    "theme_documentation_url": "https://...",
    "theme_support_url": "https://..."
  },
  {
    "name": "Colors",
    "settings": [...]
  }
]
```

### theme_info (Required First Item)

Required fields: `name` (must be `"theme_info"`), `theme_name`, `theme_author`, `theme_version`, `theme_documentation_url`

Must have exactly ONE of: `theme_support_url` OR `theme_support_email` (not both).

## Valid Setting Types

### Input Settings (require `type`, `id`, `label`)
`article`, `article_list`, `blog`, `checkbox`, `collection`, `collection_list`, `color`, `color_background`, `color_scheme`, `color_scheme_group`, `font_picker`, `html`, `image_picker`, `inline_richtext`, `link_list`, `liquid`, `metaobject`, `metaobject_list`, `number`, `page`, `paragraph`, `product`, `product_list`, `radio`, `range`, `richtext`, `select`, `text`, `text_alignment`, `textarea`, `url`, `video`, `video_url`

### Sidebar Settings (require `type`, `content`)
`header`, `paragraph`

### Type-Specific Required Fields
- `range`: requires `default`, `min`, `max`
- `select`, `radio`: requires `options` array of `{value, label}` objects
- `font_picker`: requires `default`
- `video_url`: requires `accept` array (`["youtube"]`, `["vimeo"]`, or both)
- `metaobject`, `metaobject_list`: requires `metaobject_type`
- `color_scheme_group`: requires `definition` array and `role` object

### Optional Fields
- `info`: informational text (string)
- `default`: default value (type varies)
- `placeholder`: placeholder text (for `text`, `textarea`, `number`, `html`)
- `visible_if`: Liquid expression for conditional visibility
- `limit`: max selections (for `_list` types, max 50)

## When Validating

Check `./config/settings_schema.json` for:

1. **Array structure**: Root must be a JSON array
2. **theme_info first**: First item must have `name: "theme_info"` with all required fields
3. **theme_info support**: Exactly one of `theme_support_url` or `theme_support_email`
4. **Category names**: Each category needs a `name` string (not `"theme_info"`)
5. **Setting IDs**: All `id` values must be unique across the entire file, snake_case
6. **Required fields per type**: See type-specific requirements above
7. **Labels**: Use `t:` prefix translation keys for internationalization
8. **Organization**: Categories should follow logical grouping:
   - Colors (color schemes, brand colors)
   - Typography (fonts, sizes)
   - Layout (spacing, widths)
   - Social media
   - Favicon
   - Performance/features

## When Generating

Ask the user what global settings they need, then generate with:
- Proper `theme_info` block
- Settings grouped into logical categories with `header` separators
- Translation keys (`t:` prefix) for all labels, names, info, and content
- Sensible defaults for every setting
- Correct type-specific required fields (`min`/`max`/`default` for `range`, `options` for `select`, etc.)

### Standard Category Template
```json
{
  "name": "t:settings_schema.colors.name",
  "settings": [
    {
      "type": "header",
      "content": "t:settings_schema.colors.settings.brand_colors.content"
    },
    {
      "type": "color",
      "id": "color_primary",
      "label": "t:settings_schema.colors.settings.color_primary.label",
      "default": "#121212"
    }
  ]
}
```

## Authoritative Schema

Validate against `./theme-liquid-docs/schemas/theme/theme_settings.json` which references `./theme-liquid-docs/schemas/theme/setting.json` for individual setting definitions.

Report issues as:
```
[ERROR|WARN] Description
  Found: what was found
  Expected: what is correct
  Fix: how to fix it
```
