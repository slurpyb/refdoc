# Visions

The web is not print. Embrace the fluid, unknowable canvas. Design from the content out, not the canvas in.

## Principles

### The web has no fixed dimensions

Paper has a known width and height. The browser window does not. Treating it as fixed (640px, 800px, 960px, 1024px) is a "shared consensual hallucination." Designers who impose fixed widths are fighting the medium.

> The control which designers know in the print medium, and often desire in the web medium, is simply a function of the limitation of the printed page. We should embrace the fact that the web doesn't have the same constraints, and design for this flexibility.
> -- John Allsopp, A Dao of Web Design (2000)

### Tools shape thinking

Photoshop asks you to set fixed canvas dimensions before you begin. WYSIWYG editors show you one view and imply everyone sees the same thing. Software is opinionated. Choose tools that don't impose false constraints.

> Code inevitably reflects the choices, biases and desires of its creators.

### One Web

> One Web means making, as far as is reasonable, the same information and services available to users irrespective of the device they are using.

Same content, same URL, different presentations. Do not create separate mobile sites (m.example.com). Do not segment by device. Serve one URL and adapt the presentation.

### Responsive design

Three existing technologies united under one name by Ethan Marcotte (2010):

1. **Fluid grids** -- percentages instead of pixels (available since `TABLE` layouts)
2. **Flexible images** -- browsers can resize images; intrinsic dimensions are not a limit
3. **Media queries** -- CSS rules conditional on browser dimensions

None of these were new. The breakthrough was combining them into a single approach.

### Mobile first

> Losing 80% of your screen space forces you to focus. You need to make sure that what stays on the screen is the most important set of features for your customers and your business.
> -- Luke Wroblewski

Start with the smallest screen. Add layout as an enhancement for larger screens. "The lack of a media query is your first media query." (Stephanie and Bryan Rieger)

### Content out, not canvas in

> Start designing from the content out, rather than the canvas in.
> -- Mark Boulton

Prioritise content. Mark it up semantically. Then apply presentation. This reverses centuries of canvas-first design (from the Book of Kells to Swiss Style grids) but it matches the web's nature.

### Universality is the primary design principle

> The Web should be usable by people with disabilities. It must work with any form of information... And it should be accessible from any kind of hardware that can connect to the Internet: stationary or mobile, small screen or large.
> -- Tim Berners-Lee

## For code

- Use relative units (%, em, rem, vw, vh) not fixed pixels for layout
- Start with a single-column layout that works everywhere, then add complexity via media queries
- Serve the same HTML to all devices; vary presentation with CSS
- Never use user-agent sniffing to serve different content at different URLs
- Test content readability before visual polish
- Let content determine breakpoints, not device dimensions
