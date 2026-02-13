# Validate or Generate Shopify Schema

Validate existing `{% schema %}` JSON or generate a new schema for a section/block.

## When Validating

Read the target `.liquid` file's `{% schema %}` content and check:

1. **Required fields**: `name` is present
2. **Translation keys**: `name`, all `label`, and `content` values use `t:` prefix
3. **Setting IDs**: All `id` values match `^[a-z][a-z0-9_]*$` (snake_case)
4. **Labels**: Under 30 characters
5. **Block types**: Use `@theme`, `@app`, or snake_case type names
6. **Presets**: Present if section should be addable by merchants
7. **Valid setting types**: Only these are allowed:
   - Input: `text`, `textarea`, `number`, `range`, `color`, `color_scheme`, `color_background`, `checkbox`, `select`, `radio`, `collection`, `product`, `blog`, `page`, `image_picker`, `font_picker`, `video`, `video_url`, `richtext`, `inline_richtext`, `html`, `article`, `url`, `text_alignment`, `collection_list`, `product_list`, `article_list`
   - Sidebar: `header`, `paragraph`
8. **Setting organization**: Resource pickers first, then layout, typography, color, spacing
9. **visible_if**: If used, follows `{{ block.settings.setting_id == 'value' }}` pattern

## When Generating

Ask the user what settings they need and generate a complete schema with:
- Proper translation keys for all labels and names
- Settings organized by visual impact (resource pickers first, spacing last)
- Headers to group related settings
- Sensible defaults for all settings
- Presets with default values

## Validation Against JSON Schema

The authoritative JSON schemas are at:
- Sections: `./theme-liquid-docs/schemas/theme/section.json`
- Blocks: `./theme-liquid-docs/schemas/theme/theme_block.json`
- Settings: `./theme-liquid-docs/schemas/theme/settings.json`
- Translations: `./theme-liquid-docs/schemas/translations.json`

Read the relevant schema file and validate the `{% schema %}` content against it.

Report each issue as:
```
[ERROR|WARN] Description of the issue
  Found: what was found
  Expected: what should be there
  Fix: how to fix it
```
