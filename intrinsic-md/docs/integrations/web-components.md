# Web Components

Web Components implement Every Layout primitives as portable custom elements that work in both Astro and Shopify Liquid.

## Principle Mapping

| Principle | Web Component Implementation |
|-----------|------------------------------|
| Composition over components | Layout primitives handle composition, not decoration |
| Framework-agnostic | Work in `.astro`, `.liquid`, and plain HTML |
| Hint, don't prescribe | Attributes configure layout hints, CSS does the work |
| Intrinsic over extrinsic | CSS inside components uses intrinsic layout, no media queries |
| Progressive enhancement | Components work as HTML containers even if JS fails |

## The Bridge Layer

Web Components are the portable layer between Astro (build) and Shopify Liquid (delivery):

```
Astro (.astro templates)     → <stack-l space="var(--space-m)">
Shopify Liquid (.liquid)     → <stack-l space="var(--space-m)">
                                    ↑ Same element, same behavior
```

## Every Layout Primitives as Custom Elements

### Stack

Vertical flow with consistent spacing:

```javascript
class StackLayout extends HTMLElement {
  static observedAttributes = ['space', 'recursive', 'splitAfter']

  connectedCallback() {
    this.render()
  }

  attributeChangedCallback() {
    this.render()
  }

  render() {
    const space = this.getAttribute('space') || 'var(--space-s)'
    const recursive = this.hasAttribute('recursive')
    const splitAfter = this.getAttribute('splitAfter')

    const selector = recursive ? '* + *' : ':scope > * + *'

    this.style.setProperty('--stack-space', space)

    if (!this.shadowRoot) {
      this.attachShadow({ mode: 'open' })
    }

    this.shadowRoot.innerHTML = `
      <style>
        :host {
          display: flex;
          flex-direction: column;
          justify-content: flex-start;
        }
        ::slotted(*) {
          margin-block: 0;
        }
        ::slotted(* + *) {
          margin-block-start: var(--stack-space, var(--space-s));
        }
        ${splitAfter ? `
        ::slotted(:nth-child(${splitAfter})) {
          margin-block-end: auto;
        }` : ''}
      </style>
      <slot></slot>
    `
  }
}

customElements.define('stack-l', StackLayout)
```

Usage:

```html
<stack-l space="var(--space-m-l)">
  <h2>Title</h2>
  <p>Paragraph one.</p>
  <p>Paragraph two.</p>
</stack-l>
```

### Sidebar

Two-panel layout where one panel has an intrinsic width:

```javascript
class SidebarLayout extends HTMLElement {
  static observedAttributes = ['side', 'sideWidth', 'contentMin', 'space', 'noStretch']

  connectedCallback() {
    this.render()
  }

  attributeChangedCallback() {
    this.render()
  }

  render() {
    const side = this.getAttribute('side') || 'left'
    const sideWidth = this.getAttribute('sideWidth') || undefined
    const contentMin = this.getAttribute('contentMin') || '50%'
    const space = this.getAttribute('space') || 'var(--space-s)'
    const noStretch = this.hasAttribute('noStretch')

    if (!this.shadowRoot) {
      this.attachShadow({ mode: 'open' })
    }

    this.shadowRoot.innerHTML = `
      <style>
        :host {
          display: flex;
          flex-wrap: wrap;
          gap: ${space};
          ${noStretch ? 'align-items: flex-start;' : ''}
        }
        ::slotted(*) {
          flex-grow: 1;
        }
        ::slotted(${side === 'left' ? ':first-child' : ':last-child'}) {
          flex-basis: ${sideWidth || '0'};
          flex-grow: ${sideWidth ? '0' : '1'};
        }
        ::slotted(${side === 'left' ? ':last-child' : ':first-child'}) {
          flex-basis: 0;
          flex-grow: 999;
          min-inline-size: ${contentMin};
        }
      </style>
      <slot></slot>
    `
  }
}

customElements.define('sidebar-l', SidebarLayout)
```

Usage:

```html
<sidebar-l sideWidth="15rem" contentMin="60%" space="var(--space-l)">
  <nav>Sidebar navigation</nav>
  <main>Main content area</main>
</sidebar-l>
```

### Grid

Intrinsic grid that determines column count from available space:

```javascript
class GridLayout extends HTMLElement {
  static observedAttributes = ['min', 'space']

  connectedCallback() {
    this.render()
  }

  attributeChangedCallback() {
    this.render()
  }

  render() {
    const min = this.getAttribute('min') || '15rem'
    const space = this.getAttribute('space') || 'var(--space-s)'

    if (!this.shadowRoot) {
      this.attachShadow({ mode: 'open' })
    }

    this.shadowRoot.innerHTML = `
      <style>
        :host {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(min(${min}, 100%), 1fr));
          gap: ${space};
        }
      </style>
      <slot></slot>
    `
  }
}

customElements.define('grid-l', GridLayout)
```

Usage:

```html
<grid-l min="18rem" space="var(--space-m-l)">
  <article>Card 1</article>
  <article>Card 2</article>
  <article>Card 3</article>
  <article>Card 4</article>
</grid-l>
```

### Cluster

Horizontal wrapping layout for inline elements:

```javascript
class ClusterLayout extends HTMLElement {
  static observedAttributes = ['space', 'justify', 'align']

  connectedCallback() {
    this.render()
  }

  attributeChangedCallback() {
    this.render()
  }

  render() {
    const space = this.getAttribute('space') || 'var(--space-s)'
    const justify = this.getAttribute('justify') || 'flex-start'
    const align = this.getAttribute('align') || 'center'

    if (!this.shadowRoot) {
      this.attachShadow({ mode: 'open' })
    }

    this.shadowRoot.innerHTML = `
      <style>
        :host {
          display: flex;
          flex-wrap: wrap;
          gap: ${space};
          justify-content: ${justify};
          align-items: ${align};
        }
      </style>
      <slot></slot>
    `
  }
}

customElements.define('cluster-l', ClusterLayout)
```

Usage:

```html
<cluster-l space="var(--space-s)" justify="center">
  <a href="/tag/css">CSS</a>
  <a href="/tag/html">HTML</a>
  <a href="/tag/design">Design</a>
</cluster-l>
```

### Center

Constrained, centered content:

```javascript
class CenterLayout extends HTMLElement {
  static observedAttributes = ['max', 'gutters', 'intrinsic']

  connectedCallback() {
    this.render()
  }

  attributeChangedCallback() {
    this.render()
  }

  render() {
    const max = this.getAttribute('max') || '65ch'
    const gutters = this.getAttribute('gutters') || 'var(--space-m)'
    const intrinsic = this.hasAttribute('intrinsic')

    if (!this.shadowRoot) {
      this.attachShadow({ mode: 'open' })
    }

    this.shadowRoot.innerHTML = `
      <style>
        :host {
          box-sizing: content-box;
          display: block;
          margin-inline: auto;
          max-inline-size: ${max};
          padding-inline: ${gutters};
          ${intrinsic ? `
          display: flex;
          flex-direction: column;
          align-items: center;
          ` : ''}
        }
      </style>
      <slot></slot>
    `
  }
}

customElements.define('center-l', CenterLayout)
```

### Cover

Vertical layout with a centered principal element:

```javascript
class CoverLayout extends HTMLElement {
  static observedAttributes = ['centered', 'space', 'minHeight']

  connectedCallback() {
    this.render()
  }

  attributeChangedCallback() {
    this.render()
  }

  render() {
    const centered = this.getAttribute('centered') || 'h1'
    const space = this.getAttribute('space') || 'var(--space-m)'
    const minHeight = this.getAttribute('minHeight') || '100vh'

    if (!this.shadowRoot) {
      this.attachShadow({ mode: 'open' })
    }

    this.shadowRoot.innerHTML = `
      <style>
        :host {
          display: flex;
          flex-direction: column;
          min-block-size: ${minHeight};
          padding: ${space};
        }
        ::slotted(*) {
          margin-block: ${space};
        }
        ::slotted(${centered}) {
          margin-block: auto;
        }
        ::slotted(:first-child:not(${centered})) {
          margin-block-start: 0;
        }
        ::slotted(:last-child:not(${centered})) {
          margin-block-end: 0;
        }
      </style>
      <slot></slot>
    `
  }
}

customElements.define('cover-l', CoverLayout)
```

## Light DOM Alternative

For layout primitives that need Panda CSS token classes on children, use light DOM with adopted stylesheets:

```javascript
class StackLight extends HTMLElement {
  connectedCallback() {
    const space = this.getAttribute('space') || 'var(--space-s)'
    this.style.display = 'flex'
    this.style.flexDirection = 'column'
    this.style.setProperty('--stack-space', space)
  }
}

customElements.define('stack-light', StackLight)
```

```css
/* Global stylesheet */
stack-light > * + * {
  margin-block-start: var(--stack-space, var(--space-s));
}
```

Light DOM is preferable when:
- Children need to inherit Panda CSS token classes
- Children need to participate in the document cascade
- The component is purely a layout container

## DO

- Implement Every Layout primitives as custom elements (`stack-l`, `sidebar-l`, `grid-l`, `cluster-l`, `center-l`, `cover-l`)
- Use attributes for configuration (`<stack-l space="var(--space-m)">`)
- Use CSS custom properties for theming/spacing (consumed from Utopia tokens)
- Keep Web Components portable between Astro and Shopify Liquid
- Use light DOM when children need to inherit document styles
- Let the CSS inside the component do the layout work -- no JavaScript layout logic
- Ensure components degrade gracefully to block display if JS fails

## DON'T

- Build Web Components that handle their own visual styling (colors, fonts) -- that is what Panda tokens/recipes are for
- Use Web Components for interactive behavior that needs React -- use them for LAYOUT
- Put media queries inside Web Components -- use intrinsic layout CSS
- Use JavaScript inside Web Components for layout logic -- CSS handles it
- Create complex component trees inside Shadow DOM -- keep them as thin layout wrappers
- Duplicate Panda CSS token values inside Web Component styles -- reference CSS custom properties
