# Steps

A three-step process for building anything on the web: identify core functionality, implement it with the simplest technology, then enhance.

## The process

1. **Identify core functionality.** What are people actually trying to do? Not "scrolling" or "tapping" but "reading," "writing," "sharing," "buying." Look past interface actions to meaningful verbs.

2. **Make that functionality available using the simplest possible technology.** For the web, that usually means HTML served at a URL. A news site's core is articles in HTML. A social network's core is a form that sends messages. A photo-sharing service's core is a file upload form.

3. **Enhance!** CSS for presentation. JavaScript for richer interaction. Ajax for smoother updates. WebSockets for real-time. Service Workers for offline. Each enhancement layers on top without breaking the foundation.

## The x-ray perspective

> Taking an x-ray perspective means looking "through" the complex widgets and visual styles of a design, identifying the core content and functional pieces that make up the page, and finding a simple HTML equivalent for each that will work universally.
> -- Filament Group

Look through the fancy interactive map and see a text address. Look through the off-canvas navigation and see a list of links. Look through the rich text editor and see a `TEXTAREA`.

## Applied examples

**News site:** Core = providing news. Simplest tech = HTML articles at URLs. Enhance with CSS typography, layout via media queries, custom fonts, Ajax for related content.

**Social network:** Core = sending and receiving messages. Simplest tech = HTML form with text input and submit button. Enhance with Ajax (Hijax pattern: intercept form submission), WebSockets for real-time updates, peer-to-peer connections.

**Photo sharing:** Core = sending and receiving images. Simplest tech = file upload form. Enhance with File API for client-side image manipulation, CSS filters for effects.

**Word processor:** Core = writing, sharing, editing. Simplest tech = TEXTAREA + form submission + URL sharing. Enhance with JS rich text editing, Ajax auto-save, WebSockets for collaboration, Service Workers + local storage for offline.

## Scale

This process works at three levels:

1. **Service level** -- what is the core functionality of the entire product?
2. **URL level** -- what is the core functionality of this page?
3. **Component level** -- what is the core functionality of this widget?

An interactive map component: core = showing a location (text address). First enhancement = static image. Next = interactive slippy map. Next = geolocation for distance. Next = animations for directions.

Navigation component: core = links to resources (a list of hyperlinks). Enhance into off-canvas nav, progressive disclosure, sliding/swiping/fading.

## Technical credit

> Ward Cunningham coined the term "technical debt." I like to think of the three-step layered approach as a kind of "technical credit." Taking the time to provide core functionality at the beginning gives you the freedom to go wild with experimentation from then on.

Building a solid HTML foundation is not conservative. It is what gives you permission to use cutting-edge APIs freely, because failure of the enhancement layer never destroys the core.

## For code

- Before building any feature, write down the core functionality in one sentence
- Implement that core with the simplest HTML that works
- Layer enhancements with feature detection; no enhancement is required to work everywhere
- Apply this process recursively: service, page, component
- Enhancements exist on a sliding scale, not a binary (basic vs enhanced)
