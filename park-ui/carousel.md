# Carousel

A component for displaying multiple items in a rotating slideshow format.

```tsx
import { ChevronLeftIcon, ChevronRightIcon } from 'lucide-react'
import { Center } from 'styled-system/jsx'
import { Carousel, IconButton, Text } from '@/components/ui'

export const App = () => {
  const slides = 5

  return (
    <Carousel.Root slideCount={slides}>
      <Carousel.ItemGroup>
        {Array.from({ length: slides }, (_, index) => (
          <Carousel.Item key={index} index={index}>
            <Center bg="colorPalette.subtle.bg" height="48" borderRadius="l2">
              <Text textStyle="3xl" fontWeight="semibold" color="colorPalette.subtle.fg">
                {index + 1}
              </Text>
            </Center>
          </Carousel.Item>
        ))}
      </Carousel.ItemGroup>
      <Carousel.Control>
        <Carousel.PrevTrigger asChild>
          <IconButton size="sm" variant="plain">
            <ChevronLeftIcon />
          </IconButton>
        </Carousel.PrevTrigger>
        <Carousel.IndicatorGroup />
        <Carousel.NextTrigger asChild>
          <IconButton size="sm" variant="plain">
            <ChevronRightIcon />
          </IconButton>
        </Carousel.NextTrigger>
      </Carousel.Control>
    </Carousel.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Carousel component to your project:

```bash
npx @park-ui/cli add carousel
```

## Usage

```tsx
import { Carousel } from '@/components/ui'
```

```tsx
<Carousel.Root>
  <Carousel.ItemGroup>
    <Carousel.Item  />
  </Carousel.ItemGroup>
  <Carousel.Control>
    <Carousel.PrevTrigger/>
    <Carousel.IndicatorGroup>
      <Carousel.Indicator />
    </Carousel.IndicatorGroup>
    <Carousel.NextTrigger />
  </Carousel.Control>
</Carousel.Root>
```

## Shortcuts

### IndicatorGroup

The `Carousel.IndicatorGroup` automatically renders indicators for each page. Instead of:

```tsx
<Carousel.IndicatorGroup>
  <Carousel.Indicator index={0} />
  <Carousel.Indicator index={1} />
  {/* ... */}
</Carousel.IndicatorGroup>
```
If you don't need to customize the indicators, you can use the shortcut:

```tsx
<Carousel.IndicatorGroup />
```

## Examples

### Multiple

Set the `slidesPerPage` prop to show multiple items per page.

```tsx
import { ChevronLeftIcon, ChevronRightIcon } from 'lucide-react'
import { Center } from 'styled-system/jsx'
import { Carousel, IconButton, Text } from '@/components/ui'

export const App = () => {
  const slides = 10

  return (
    <Carousel.Root slideCount={slides} slidesPerPage={2}>
      <Carousel.ItemGroup>
        {Array.from({ length: slides }, (_, index) => (
          <Carousel.Item key={index} index={index}>
            <Center bg="colorPalette.subtle.bg" height="40" borderRadius="l2">
              <Text textStyle="3xl" fontWeight="semibold" color="colorPalette.subtle.fg">
                {index + 1}
              </Text>
            </Center>
          </Carousel.Item>
        ))}
      </Carousel.ItemGroup>
      <Carousel.Control>
        <Carousel.PrevTrigger asChild>
          <IconButton size="sm" variant="plain">
            <ChevronLeftIcon />
          </IconButton>
        </Carousel.PrevTrigger>
        <Carousel.IndicatorGroup />
        <Carousel.NextTrigger asChild>
          <IconButton size="sm" variant="plain">
            <ChevronRightIcon />
          </IconButton>
        </Carousel.NextTrigger>
      </Carousel.Control>
    </Carousel.Root>
  )
}

```

### Auto Play

Set the `autoPlay` prop to enable automatic sliding.

```tsx
import { ChevronLeftIcon, ChevronRightIcon } from 'lucide-react'
import { Center } from 'styled-system/jsx'
import { Carousel, IconButton, Text } from '@/components/ui'

export const App = () => {
  const slides = 5

  return (
    <Carousel.Root slideCount={slides} autoplay={{ delay: 2000 }} loop>
      <Carousel.ItemGroup>
        {Array.from({ length: slides }, (_, index) => (
          <Carousel.Item key={index} index={index}>
            <Center bg="colorPalette.subtle.bg" height="40" borderRadius="l2">
              <Text textStyle="3xl" fontWeight="semibold" color="colorPalette.subtle.fg">
                {index + 1}
              </Text>
            </Center>
          </Carousel.Item>
        ))}
      </Carousel.ItemGroup>
      <Carousel.Control>
        <Carousel.PrevTrigger asChild>
          <IconButton size="sm" variant="plain">
            <ChevronLeftIcon />
          </IconButton>
        </Carousel.PrevTrigger>
        <Carousel.IndicatorGroup />
        <Carousel.NextTrigger asChild>
          <IconButton size="sm" variant="plain">
            <ChevronRightIcon />
          </IconButton>
        </Carousel.NextTrigger>
      </Carousel.Control>
    </Carousel.Root>
  )
}

```

### Images

Here is an example of a carousel displaying images.

```tsx
import { ChevronLeftIcon, ChevronRightIcon } from 'lucide-react'
import { Carousel, IconButton, Image } from '@/components/ui'

export const App = () => {
  return (
    <Carousel.Root slideCount={images.length} inline>
      <Carousel.ItemGroup borderRadius="l3">
        {images.map((image, index) => (
          <Carousel.Item key={index} index={index}>
            <Image src={image} width="full" height="80" />
          </Carousel.Item>
        ))}
      </Carousel.ItemGroup>
      <Carousel.Control>
        <Carousel.PrevTrigger asChild>
          <IconButton size="xs" variant="plain">
            <ChevronLeftIcon />
          </IconButton>
        </Carousel.PrevTrigger>
        <Carousel.IndicatorGroup />
        <Carousel.NextTrigger asChild>
          <IconButton size="xs" variant="plain">
            <ChevronRightIcon />
          </IconButton>
        </Carousel.NextTrigger>
      </Carousel.Control>
    </Carousel.Root>
  )
}

const images = [
  'https://tinyurl.com/5b6ka8jd',
  'https://tinyurl.com/7rmccdn5',
  'https://tinyurl.com/59jxz9uu',
  'https://tinyurl.com/6jurv23t',
  'https://tinyurl.com/yp4rfum7',
]

```

### Vertical

Set the `orientation` prop to `vertical` to create a vertical carousel.

```tsx
import { ChevronDownIcon, ChevronUpIcon } from 'lucide-react'
import { Center } from 'styled-system/jsx'
import { Carousel, IconButton, Text } from '@/components/ui'

export const App = () => {
  const slides = 5

  return (
    <Carousel.Root slideCount={slides} orientation="vertical">
      <Carousel.ItemGroup>
        {Array.from({ length: slides }, (_, index) => (
          <Carousel.Item key={index} index={index}>
            <Center bg="colorPalette.subtle.bg" borderRadius="l2" height="full" flex="1">
              <Text textStyle="3xl" fontWeight="semibold" color="colorPalette.subtle.fg">
                {index + 1}
              </Text>
            </Center>
          </Carousel.Item>
        ))}
      </Carousel.ItemGroup>
      <Carousel.Control>
        <Carousel.PrevTrigger asChild>
          <IconButton size="sm" variant="plain">
            <ChevronUpIcon />
          </IconButton>
        </Carousel.PrevTrigger>
        <Carousel.IndicatorGroup />
        <Carousel.NextTrigger asChild>
          <IconButton size="sm" variant="plain">
            <ChevronDownIcon />
          </IconButton>
        </Carousel.NextTrigger>
      </Carousel.Control>
    </Carousel.Root>
  )
}

```

### Scroll To

Use the `scrollTo` method to programmatically navigate to a specific slide.

```tsx
'use client'
import { useCarouselContext } from '@ark-ui/react'
import { ChevronLeftIcon, ChevronRightIcon } from 'lucide-react'
import { Center } from 'styled-system/jsx'
import { Button, Carousel, IconButton, Text } from '@/components/ui'

export const App = () => {
  const slides = 5

  return (
    <Carousel.Root slideCount={slides}>
      <ScrollToTrigger />
      <Carousel.ItemGroup>
        {Array.from({ length: slides }, (_, index) => (
          <Carousel.Item key={index} index={index}>
            <Center bg="colorPalette.subtle.bg" height="40" borderRadius="l2">
              <Text textStyle="3xl" fontWeight="semibold" color="colorPalette.subtle.fg">
                {index + 1}
              </Text>
            </Center>
          </Carousel.Item>
        ))}
      </Carousel.ItemGroup>
      <Carousel.Control>
        <Carousel.PrevTrigger asChild>
          <IconButton size="sm" variant="plain">
            <ChevronLeftIcon />
          </IconButton>
        </Carousel.PrevTrigger>
        <Carousel.IndicatorGroup />
        <Carousel.NextTrigger asChild>
          <IconButton size="sm" variant="plain">
            <ChevronRightIcon />
          </IconButton>
        </Carousel.NextTrigger>
      </Carousel.Control>
    </Carousel.Root>
  )
}

const ScrollToTrigger = () => {
  const carousel = useCarouselContext()

  return (
    <Button variant="outline" size="sm" alignSelf="start" onClick={() => carousel.scrollTo(3)}>
      Go to slide 4
    </Button>
  )
}

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `slideCount`* | - | `number`<br/>The total number of slides.
Useful for SSR to render the initial ating the snap points. |
| `size` | 'md' | `'md'` |
| `allowMouseDrag` | false | `boolean`<br/>Whether to allow scrolling via dragging with mouse |
| `autoplay` | false | `boolean | { delay: number }`<br/>Whether to scroll automatically. The default delay is 4000ms. |
| `defaultPage` | 0 | `number`<br/>The initial page to scroll to when rendered.
Use when you don't need to control the page of the carousel. |
| `inViewThreshold` | 0.6 | `number | number[]`<br/>The threshold for determining if an item is in view. |
| `loop` | false | `boolean`<br/>Whether the carousel should loop around. |
| `orientation` | \horizontal\ | `'horizontal' | 'vertical'`<br/>The orientation of the element. |
| `slidesPerMove` | \auto\ | `number | 'auto'`<br/>The number of slides to scroll at a time.

When set to `auto`, the number of slides to scroll is determined by the
`slidesPerPage` property. |
| `slidesPerPage` | 1 | `number`<br/>The number of slides to show at a time. |
| `snapType` | \mandatory\ | `'proximity' | 'mandatory'`<br/>The snap type of the item. |
| `spacing` | \0px\ | `string`<br/>The amount of space between items. |
| `inline` | - | `boolean` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `ids` | - | `Partial<{
  root: string
  item: (index: number) => string
  itemGroup: string
  nextTrigger: string
  prevTrigger: string
  indicatorGroup: string
  indicator: (index: number) => string
}>`<br/>The ids of the elements in the carousel. Useful for composition. |
| `onAutoplayStatusChange` | - | `(details: AutoplayStatusDetails) => void`<br/>Function called when the autoplay status changes. |
| `onDragStatusChange` | - | `(details: DragStatusDetails) => void`<br/>Function called when the drag status changes. |
| `onPageChange` | - | `(details: PageChangeDetails) => void`<br/>Function called when the page changes. |
| `padding` | - | `string`<br/>Defines the extra space added around the scrollable area,
enabling nearby items to remain partially in view. |
| `page` | - | `number`<br/>The controlled page of the carousel. |
| `translations` | - | `IntlTranslations`<br/>The localized messages to use. |

### Indicator

| Prop | Default | Type |
| --- | --- | --- |
| `index`* | - | `number`<br/>The index of the indicator. |
| `readOnly` | false | `boolean`<br/>Whether the indicator is read only. |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |

### Item

| Prop | Default | Type |
| --- | --- | --- |
| `index`* | - | `number`<br/>The index of the item. |
| `snapAlign` | \start\ | `'center' | 'start' | 'end'`<br/>The snap alignment of the item. |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |