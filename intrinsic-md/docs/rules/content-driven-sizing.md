# Content-Driven Sizing

Never prescribe fixed dimensions on containers. Let content determine size; use constraints (min/max) as suggestions, not prescriptions.

## DON'T

```css
.card {
  width: 350px;
  height: 400px;
}

.hero {
  height: 100vh;
}

/* Padding hack for aspect ratio */
.video-wrapper {
  position: relative;
  padding-bottom: 56.25%;
  height: 0;
}
```

## DO

```css
.card {
  max-inline-size: 35rem;
}

.hero {
  min-block-size: 100vh;
  min-block-size: 100dvb;
}

.video-wrapper {
  aspect-ratio: 16 / 9;
}
```

### Global border-box

```css
*,
*::before,
*::after {
  box-sizing: border-box;
}
```

### Let auto handle inline sizing

```css
/* Block elements are already full-width by default.
   Don't set inline-size: 100% unless inside flex/grid. */
.container {
  max-inline-size: 80rem;
  margin-inline: auto;
}
```

### Constraints, not prescriptions

```css
/* Suggest, don't prescribe */
.sidebar {
  flex-basis: 20rem;   /* ideal size */
  flex-grow: 1;        /* can grow */
  /* no fixed width */
}

.prose {
  max-inline-size: 60ch;  /* readable measure */
  /* inline-size is auto */
}

img {
  max-inline-size: 100%;
  block-size: auto;
}
```

## Rules

1. Never set `width` or `height` (or `inline-size` / `block-size`) on containers
2. Use `max-inline-size` to cap width; use `min-block-size` to guarantee minimum height
3. Use `aspect-ratio` property for aspect ratios, never padding hacks
4. Apply `box-sizing: border-box` globally
5. Default `inline-size` is `auto` -- leave it alone
6. Use `flex-basis` for ideal sizes within flex containers
7. Images and media: `max-inline-size: 100%; block-size: auto`
