# Scroll Area

A container component with customizable scrollbars for overflowing content.

```tsx
import { loremIpsum } from 'lorem-ipsum'
import { ScrollArea } from '@/components/ui'

export const App = () => {
  return (
    <ScrollArea.Root height="36">
      <ScrollArea.Viewport>
        <ScrollArea.Content
          spaceY="3"
          textStyle="sm"
          dangerouslySetInnerHTML={{
            __html: loremIpsum({ count: 10, format: 'html', units: 'paragraphs' }),
          }}
        />
      </ScrollArea.Viewport>
      <ScrollArea.Scrollbar />
      <ScrollArea.Corner />
    </ScrollArea.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Scroll-area component to your project:

```bash
npx @park-ui/cli add scroll-area
```

## Usage

```tsx
import { ScrollArea } from '@/components/ui'
```

```tsx
<ScrollArea.Root>
  <ScrollArea.Viewport>
    <ScrollArea.Content />
  </ScrollArea.Viewport>
  <ScrollArea.Scrollbar>
    <ScrollArea.Thumb />
  </ScrollArea.Scrollbar>
  <ScrollArea.Corner />
</ScrollArea.Root>
```

## Examples

### Visibility

Use the `scrollbar` prop to change the scrollbar visibility behavior.

```tsx
import { loremIpsum } from 'lorem-ipsum'
import { Stack } from 'styled-system/jsx'
import { Heading, ScrollArea } from '@/components/ui'

export const App = () => {
  const variants = ['auto', 'visible'] as const
  return (
    <Stack gap="6">
      {variants.map((variant) => (
        <Stack key={variant}>
          <Heading as="h3">Scrollbar: {variant}</Heading>
          <ScrollArea.Root height="36" scrollbar={variant}>
            <ScrollArea.Viewport>
              <ScrollArea.Content
                spaceY="3"
                textStyle="sm"
                dangerouslySetInnerHTML={{
                  __html: loremIpsum({ count: 10, format: 'html', units: 'paragraphs' }),
                }}
              />
            </ScrollArea.Viewport>
            <ScrollArea.Scrollbar />
            <ScrollArea.Corner />
          </ScrollArea.Root>
        </Stack>
      ))}
    </Stack>
  )
}

```

### Sizes

Use the `size` prop to change the size of the scroll area. This affects the scrollbar thickness and content padding.

```tsx
import { loremIpsum } from 'lorem-ipsum'
import { Stack } from 'styled-system/jsx'
import { Heading, ScrollArea } from '@/components/ui'

export const App = () => {
  const sizes = ['xs', 'sm', 'md', 'lg'] as const
  return (
    <Stack gap="6">
      {sizes.map((size) => (
        <Stack key={size}>
          <Heading as="h3">Size: {size}</Heading>
          <ScrollArea.Root height="36" size={size} scrollbar="visible">
            <ScrollArea.Viewport>
              <ScrollArea.Content
                spaceY="3"
                textStyle="sm"
                dangerouslySetInnerHTML={{
                  __html: loremIpsum({
                    count: 10,
                    format: 'html',
                    units: 'paragraphs',
                  }),
                }}
              />
            </ScrollArea.Viewport>
            <ScrollArea.Scrollbar />
            <ScrollArea.Corner />
          </ScrollArea.Root>
        </Stack>
      ))}
    </Stack>
  )
}

```

### Horizontal

The scroll area automatically supports horizontal scrolling when content overflows horizontally.

```tsx
import { Center, HStack } from 'styled-system/jsx'
import { ScrollArea } from '@/components/ui'

export const App = () => (
  <ScrollArea.Root scrollbar="visible">
    <ScrollArea.Viewport pb="1">
      <ScrollArea.Content>
        <HStack gap="3">
          {Array.from({ length: 12 }, (_, i) => (
            <Center key={i} h="20" w="40" bg="gray.subtle.bg" borderRadius="l2">
              {i + 1}
            </Center>
          ))}
        </HStack>
      </ScrollArea.Content>
    </ScrollArea.Viewport>
    <ScrollArea.Scrollbar orientation="horizontal" />
    <ScrollArea.Corner />
  </ScrollArea.Root>
)

```

### Virtualization

Use `@tanstack/react-virtual` to handle large datasets efficiently by rendering only visible items.

```tsx
'use client'
import { useVirtualizer } from '@tanstack/react-virtual'
import { useRef } from 'react'
import { Box, Center } from 'styled-system/jsx'
import { ScrollArea } from '@/components/ui'

export const App = () => {
  const scrollRef = useRef<HTMLDivElement>(null)

  const rowVirtualizer = useVirtualizer({
    count: 200,
    getScrollElement: () => scrollRef.current,
    estimateSize: () => 40,
    gap: 8,
  })

  return (
    <ScrollArea.Root height="72">
      <ScrollArea.Viewport ref={scrollRef}>
        <ScrollArea.Content>
          <Box
            position="relative"
            width="full"
            style={{
              height: `${rowVirtualizer.getTotalSize()}px`,
            }}
          >
            {rowVirtualizer.getVirtualItems().map((virtualItem) => (
              <Center
                key={virtualItem.key}
                bg="gray.subtle.bg"
                position="absolute"
                inset="0"
                style={{
                  height: `${virtualItem.size}px`,
                  transform: `translateY(${virtualItem.start}px)`,
                }}
              >
                Item #{virtualItem.index}
              </Center>
            ))}
          </Box>
        </ScrollArea.Content>
      </ScrollArea.Viewport>
      <ScrollArea.Scrollbar>
        <ScrollArea.Thumb />
      </ScrollArea.Scrollbar>
    </ScrollArea.Root>
  )
}

```

### Infinite Scroll

Here is an example of implementing infinite scroll with the scroll area component.

```tsx
'use client'
import { useVirtualizer } from '@tanstack/react-virtual'
import { useEffect, useRef, useState } from 'react'
import { Box, Center } from 'styled-system/jsx'
import { ScrollArea } from '@/components/ui'

export const App = () => {
  const scrollRef = useRef<HTMLDivElement>(null)
  const [items, setItems] = useState(() => Array.from({ length: 20 }, (_, i) => `Item #${i + 1}`))
  const [isLoading, setIsLoading] = useState(false)

  const hasMore = items.length < 200

  const rowVirtualizer = useVirtualizer({
    count: hasMore ? items.length + 1 : items.length,
    getScrollElement: () => scrollRef.current,
    estimateSize: () => 40,
    overscan: 5,
    gap: 8,
  })

  const virtualItems = rowVirtualizer.getVirtualItems()

  useEffect(() => {
    const lastItem = virtualItems[virtualItems.length - 1]
    if (!lastItem || !hasMore || isLoading) return

    if (lastItem.index >= items.length - 1) {
      setIsLoading(true)
      setTimeout(() => {
        setItems((prev) => [
          ...prev,
          ...Array.from({ length: 20 }, (_, i) => `Item #${prev.length + i + 1}`),
        ])
        setIsLoading(false)
      }, 750)
    }
  }, [virtualItems, hasMore, isLoading, items.length])

  return (
    <ScrollArea.Root height="72">
      <ScrollArea.Viewport ref={scrollRef}>
        <ScrollArea.Content>
          <Box
            position="relative"
            width="full"
            style={{ height: `${rowVirtualizer.getTotalSize()}px` }}
          >
            {virtualItems.map((virtualItem) => {
              const isLoaderRow = virtualItem.index > items.length - 1
              const item = items[virtualItem.index]

              return (
                <Center
                  key={virtualItem.key}
                  bg="gray.subtle.bg"
                  position="absolute"
                  inset="0"
                  style={{
                    height: `${virtualItem.size}px`,
                    transform: `translateY(${virtualItem.start}px)`,
                  }}
                >
                  {isLoaderRow ? (hasMore ? 'Loading more...' : 'Nothing more to load') : item}
                </Center>
              )
            })}
          </Box>
        </ScrollArea.Content>
      </ScrollArea.Viewport>
      <ScrollArea.Scrollbar>
        <ScrollArea.Thumb />
      </ScrollArea.Scrollbar>
    </ScrollArea.Root>
  )
}

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `scrollbar` | 'auto' | `'auto' | 'visible'` |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg'` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `ids` | - | `Partial<{ root: string; viewport: string; content: string; scrollbar: string; thumb: string }>`<br/>The ids of the scroll area elements |

### Scrollbar

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `orientation` | - | `Orientation` |