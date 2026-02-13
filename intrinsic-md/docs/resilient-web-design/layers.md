# Layers

Apply web technologies in layers: HTML first, then CSS, then JavaScript. Each layer enhances the one below. Each layer can fail independently without destroying what's beneath it.

## Principles

### Shearing layers

From Stewart Brand (via Frank Duffy): a building is several layers of longevity, each moving at a different timescale. On the web:

1. **Domain names** -- geological timescale (the site)
2. **HTML** -- structure (the building)
3. **CSS** -- presentation (the skin)
4. **JavaScript** -- behaviour (the services)
5. **Content** -- changes hourly or by the minute (the stuff)

Each layer depends on the layer below. Each can change independently. The accumulation of layers enables new possibilities ("the adjacent possible").

### Progressive enhancement

Start from the lowest common denominator (a well-marked-up HTML document) and layer enhancements on top. There is no limit to how far you can go from that foundation.

> Progressive Enhancement frees us to focus on the costs of building features for modern browsers, without worrying much about leaving anyone out.
> -- Scott Jehl

This is not about designing for the lowest common denominator. It is about starting there and building up.

### Websites do not need to look the same in every browser

> There is a difference between support and optimization.
> -- Brad Frost

*Support* every browser. *Optimise* for none. A ten-year-old browser and the newest device should both access the content. They should not get the same experience.

### Feature detection, not browser detection

Before using a JavaScript feature, test for it. Don't ask "which browser are you?" -- ask "do you support this feature?"

```javascript
if (document.querySelector && window.addEventListener) {
    // Enhance!
}
```

Two rules:
1. This is feature detection, not browser detection (no user-agent sniffing)
2. There is no `else` statement. Non-supporting browsers simply don't get the enhancement.

### Core functionality vs enhancement

The trick is identifying what is core and what is enhancement. The Boston Globe's responsive site used progressive enhancement:

> Lots of cool features on the Boston Globe don't work when JS breaks; "reading the news" is not one of them.
> -- Mat Marquis

Progressive enhancement means providing *core* functionality to everyone. After that, each browser gets what it can handle.

## For code

- Deliver core content as HTML in the initial server response
- Apply CSS as a presentation layer; layout is an enhancement
- Use feature detection (`if` with no `else`) before applying JS enhancements
- Never use user-agent strings to determine capabilities
- Test by peeling back layers: does it work without JS? Without CSS? Is the HTML meaningful on its own?
- Treat each layer as independently deployable and independently fallible
