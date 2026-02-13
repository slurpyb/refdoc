# Shopify Liquid Review

Review Liquid files for common mistakes against this project's standards. Check every item below and report violations with file path and line number.

## Checks

### Structure
- Snippets and statically-rendered blocks MUST have `{% doc %}` as their first tag with `@param` and `@example`
- Sections and blocks MUST have a `{% schema %}` tag with valid JSON
- Blocks MUST include `{{ block.shopify_attributes }}` on their root element
- Schema `name` and `label` values MUST use translation keys (`t:...`)
- Schema setting `id` values MUST be snake_case (`^[a-z][a-z0-9_]*$`)

### Liquid Syntax
- No invented filters, tags, or objects -- only use ones from `./theme-liquid-docs/ai/claude/CLAUDE.md`
- No parentheses in conditions (not supported in Liquid)
- No ternary operators (not supported in Liquid) -- use `{% if %}` instead
- No `product['title']` bracket notation -- use `product.title` dot notation
- No `{% include %}` inside rendered snippets -- use `{% render %}` only
- For loops max 50 iterations -- use `{% paginate %}` for larger arrays
- `{% stylesheet %}` and `{% javascript %}` tags only in snippets, blocks, and sections (not layouts or templates)
- Liquid is NOT rendered inside `{% javascript %}` or `{% stylesheet %}` tags -- no Liquid code inside them
- Each file can have only ONE `{% javascript %}` and ONE `{% stylesheet %}` tag

### Localization
- All user-facing hardcoded strings MUST use `{{ 'key' | t }}` translation filter
- Translation keys max 3 levels deep, snake_case
- Sentence case for all user-facing text (not Title Case)

### CSS
- No ID selectors
- No `!important` unless commented with justification
- BEM naming: `.block__element--modifier`
- Use CSS variables for settings values, not inline Liquid in `{% stylesheet %}`
- Scope CSS variables to their component (namespace them)
- Use logical properties (`padding-inline`, `margin-block`, etc.) over physical ones
- Never hardcode colors -- use color scheme variables
- No nesting beyond first level (except media queries and state selectors)

### JavaScript
- Zero external dependencies -- native browser APIs only
- Web Components via Component framework
- `const` over `let`, early returns over nested conditionals
- JSDoc `@typedef` for refs, `@param`/`@returns` on public methods
- `async/await` over `.then()` chaining
- `URL`/`URLSearchParams` over string concatenation for URLs

### Performance
- Prefer inlining Liquid over excessive `{% assign %}` variables
- Use `{% liquid %}` blocks for multiline logic
- Lazy load images with `loading="lazy"`

## Output Format

For each violation found:
```
[SEVERITY] file:line - Description
  Standard: Which standard was violated
  Fix: How to fix it
```

Severities: ERROR (will break), WARN (bad practice), INFO (improvement)

If the user provides specific files, review only those. Otherwise review all `.liquid` files in the current project.
