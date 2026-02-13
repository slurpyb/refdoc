# Astro

Astro IS progressive enhancement. Static HTML by default, islands for interactivity.

## Principle Mapping

| Principle | Astro Implementation |
|-----------|---------------------|
| Progressive enhancement | Static HTML default, `client:*` directives layer JS |
| HTML first | `.astro` files render to HTML+CSS with zero JS |
| Declarative over imperative | `.astro` templates are declarative HTML structure |
| Content out, not canvas in | Content Collections determine their own presentation |
| Hint, don't prescribe | Server renders HTML, browser handles layout intrinsically |

## How It Works

### .astro = The HTML-First Layer

Every `.astro` file compiles to real HTML. No runtime, no virtual DOM, no hydration cost.

```astro
---
// This runs at build time. Zero JS ships to the client.
const products = await getCollection('products')
---
<section>
  <stack-l space="var(--space-m-l)">
    {products.map(product => (
      <article data-state="default">
        <h2>{product.data.title}</h2>
        <p>{product.data.description}</p>
      </article>
    ))}
  </stack-l>
</section>
```

### Layered Enhancement with client:* Directives

Each directive maps to a level of progressive enhancement (Resilient Web Design Ch 5):

```astro
<!-- Level 1: No directive. Pure HTML+CSS. Zero JS. -->
<ProductCard title={title} price={price} />

<!-- Level 2: Load JS when browser is idle. Non-critical interactivity. -->
<SearchFilter client:idle />

<!-- Level 3: Load JS when element scrolls into view. Below-fold content. -->
<ReviewCarousel client:visible />

<!-- Level 4: Load JS immediately. Critical interactivity above the fold. -->
<CartDrawer client:load />
```

### Server Islands for Dynamic Content

`server:defer` renders dynamic/personalized content without blocking the static shell:

```astro
---
// The page shell renders instantly as static HTML.
---
<Layout>
  <h1>Product Page</h1>
  <ProductDetails product={product} />

  <!-- This renders server-side but doesn't block the static shell -->
  <PersonalizedRecommendations server:defer>
    <p slot="fallback">Loading recommendations...</p>
  </PersonalizedRecommendations>
</Layout>
```

### Content Collections = Content-Driven Design

Content Collections enforce structured content that determines its own presentation:

```typescript
// src/content/config.ts
import { defineCollection, z } from 'astro:content'

const products = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    price: z.number(),
    layout: z.enum(['standard', 'featured', 'compact']).default('standard'),
  }),
})
```

The `layout` field is a hint from content, not a prescription from code.

### Real URLs, Real HTML

Every Astro page is a real HTML document with a real URL. No client-side routing, no JavaScript-dependent navigation:

```
src/pages/
  index.astro        → /
  products/
    index.astro      → /products/
    [slug].astro     → /products/blue-widget/
```

## DO

- Use `.astro` for layout, structure, and content delivery (zero JS)
- Use React only for genuinely interactive islands (forms, carousels, search, cart)
- Use `server:defer` for personalized/dynamic content that should not block rendering
- Fetch data server-side in the frontmatter fence (`---`)
- Use Content Collections for structured content
- Let each page be a real HTML document with a real URL

## DON'T

- Use React for everything -- most components should be `.astro` (zero JS)
- Use `client:load` on everything -- consider `client:idle` or `client:visible` first
- Fetch content in client-side `useEffect` -- use Astro's server-side data fetching
- Build SPA-style client routing -- each page is a real HTML document
- Use `.astro` files as thin wrappers around React components
- Ship JavaScript for content that works as static HTML

## Decision: .astro or React?

```
Does this component need browser interactivity?
  NO  → .astro (zero JS)
  YES → Does it need state management or event handlers?
    NO  → .astro + vanilla JS or Web Component
    YES → React island with appropriate client:* directive
      Is it above the fold and critical?
        YES → client:load
        NO  → Is it below the fold?
          YES → client:visible
          NO  → client:idle
```
