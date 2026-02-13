# Text

A typography component for displaying body text and paragraphs.

```tsx
import { Text } from '@/components/ui'

export const App = () => {
  return <Text>Sphinx of black quartz, judge my vow.</Text>
}

```

## Installation

Use the Park UI CLI to add the Text component to your project:

```bash
npx @park-ui/cli add text
```

## Usage

```tsx
import { Text } from '@/components/ui'
```

```tsx
<Text>This is the text component</Text>
```

## Examples

### Sizes

Use the `textStyle` prop to change the size of the text.

```tsx
import { Stack } from 'styled-system/jsx'
import { Text } from '@/components/ui'

export const App = () => {
  return (
    <Stack gap="0">
      <Text textStyle="xs">Ag</Text>
      <Text textStyle="sm">Ag</Text>
      <Text textStyle="md">Ag</Text>
      <Text textStyle="lg">Ag</Text>
      <Text textStyle="xl">Ag</Text>
      <Text textStyle="2xl">Ag</Text>
      <Text textStyle="3xl">Ag</Text>
      <Text textStyle="4xl">Ag</Text>
      <Text textStyle="5xl">Ag</Text>
      <Text textStyle="6xl">Ag</Text>
      <Text textStyle="7xl">Ag</Text>
    </Stack>
  )
}

```

### Weights

Use the `fontWeight` prop to change the weight of the text.

```tsx
import { Stack } from 'styled-system/jsx'
import { Text } from '@/components/ui'

export const App = () => {
  return (
    <Stack>
      <Text fontWeight="light">Sphinx of black quartz, judge my vow.</Text>
      <Text fontWeight="normal">Sphinx of black quartz, judge my vow.</Text>
      <Text fontWeight="medium">Sphinx of black quartz, judge my vow.</Text>
      <Text fontWeight="semibold">Sphinx of black quartz, judge my vow.</Text>
      <Text fontWeight="bold">Sphinx of black quartz, judge my vow.</Text>
    </Stack>
  )
}

```

### Truncation

Use the `truncate` prop to truncate the text after a single line.

```tsx
import { Flex } from 'styled-system/jsx'
import { Text } from '@/components/ui'

export const App = () => {
  return (
    <Flex maxW="sm">
      <Text truncate>Lorem ipsum dolor sit amet, consectetur adipiscing elit.</Text>
    </Flex>
  )
}

```

### Line Clamp

Use the `lineClamp` prop to truncate the text after a certain number of lines.

<ComponentExample name="lineClamp" />

### Ref

Here's how to access the underlying element reference

```tsx
'use client'
import { useRef } from 'react'
import { Text } from '@/components/ui'

export const App = () => {
  const ref = useRef<HTMLParagraphElement>(null)
  return <Text ref={ref}>Lorem ipsum dolor sit amet, consectetur adipiscing elit.</Text>
}

```

## Props

<PropsTable />